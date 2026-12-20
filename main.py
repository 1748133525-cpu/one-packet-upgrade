"""Write a one-line upgrade for instant noodles."""

from pathlib import Path

ENTRY = (
    "Sizzle the seasoning packet in butter with sliced garlic for 30 seconds "
    "before adding water; it blooms into a glossy, toasty broth that tastes "
    "slow-simmered, not powdered."
)
OUTPUT_PATH = Path("/output/entry.txt")
MAX_CHARACTERS = 180


def validate(entry: str) -> None:
    """Enforce the bounty format before anything is written."""
    assert entry == entry.strip(), "entry must not have surrounding whitespace"
    assert entry, "entry must not be empty"
    assert "\n" not in entry and "\r" not in entry, "entry must be one line"
    assert len(entry) <= MAX_CHARACTERS, "entry exceeds 180 characters"
    assert entry.isascii() and entry.isprintable(), "entry must be printable English text"
    assert entry.endswith("."), "entry must be a complete sentence"


def main() -> None:
    validate(ENTRY)

    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
