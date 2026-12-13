"""Write a one-line Yelp-style review from a game character to /output/entry.txt."""

import os

ENTRY = "★★☆☆☆ He skips every cutscene, then asks why we're fighting God. Sir, God covered that. In the cutscene."


def validate(entry: str) -> None:
    """Enforce the gate: non-blank, single line, 1-199 characters."""
    assert entry.strip(), "entry must be non-blank"
    assert "\n" not in entry and "\r" not in entry, "entry must be a single line"
    assert 1 <= len(entry) <= 199, "entry must be 1-199 characters"


def main() -> None:
    validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
