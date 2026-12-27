"""One-Line Recipe for the Perfect Grilled Cheese.

Writes a single cookable sentence (1-200 characters) to entry.txt.
The trick: a dusting of Parmesan on the buttered outsides fries into a
lacy, crisp frico crust while the cheddar inside melts.
"""

import os
from pathlib import Path

MAX_CHARS = 200

# Built in cooking order: fat on the crust first, then the filling,
# then the low-and-slow fry that melts the middle before it burns.
_CRUST = "Butter two sourdough slices edge to edge, dust the outsides with grated Parmesan"
_FILLING = "sandwich sharp cheddar"
_COOK = "cook low and slow 4 minutes per side until lacy-crisp outside and molten inside"
ENTRY = f"{_CRUST}, {_FILLING}, and {_COOK}."


def validate(sentence: str) -> str:
    """Enforce the bounty rules: one sentence, 1-MAX_CHARS characters."""
    if not 1 <= len(sentence) <= MAX_CHARS:
        raise ValueError(f"entry must be 1-{MAX_CHARS} characters, got {len(sentence)}")
    if not sentence.endswith(".") or sentence.count(".") != 1:
        raise ValueError("entry must be exactly one sentence ending in a period")
    if "\n" in sentence:
        raise ValueError("entry must fit on one line")
    return sentence


def output_dir() -> Path:
    """OUTPUT_DIR wins, then MAKEFUN_OUTPUT_DIR, else the bounty default."""
    chosen = os.environ.get("OUTPUT_DIR") or os.environ.get("MAKEFUN_OUTPUT_DIR")
    return Path(chosen or "/output")


def main() -> None:
    target = output_dir()
    target.mkdir(parents=True, exist_ok=True)
    (target / "entry.txt").write_text(validate(ENTRY), encoding="utf-8")


if __name__ == "__main__":
    main()
