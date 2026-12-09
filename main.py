#!/usr/bin/env python3
"""Write a compact inspired-by perfume recipe to entry.txt."""

import os
from pathlib import Path

# Percentages of the finished blend; the fourteen scent notes total 20%.
FORMULA = (
    ("80", "perfume alcohol"),
    ("3", "orange"),
    ("2.5", "mandarin"),
    ("2", "bergamot"),
    ("1.5", "orange blossom"),
    ("2", "Turkish rose"),
    ("1.5", "jasmine"),
    ("1", "ylang ylang"),
    ("1", "mimosa"),
    ("1.5", "patchouli"),
    ("1.5", "white musk"),
    ("1", "vanilla"),
    (".75", "vetiver"),
    (".5", "tonka"),
    (".25", "opoponax"),
)

FINISH = (
    "Macerate dark 21d, shake daily, rest 3d. "
    "Patch-test; no flame/eyes."
)


def build_entry():
    ingredients = ",".join(f"{amount} {name}" for amount, name in FORMULA)
    return f"Inspired-by %: {ingredients}. {FINISH}"


def main():
    entry = build_entry()
    if not 1 <= len(entry) <= 280:
        raise ValueError("entry must contain 1 to 280 characters")
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(entry, encoding="utf-8")


if __name__ == "__main__":
    main()
