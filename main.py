"""Cold brew concentrate recipe entry for make.fun.

Writes one recipe line (<=180 chars) to /output/entry.txt.
Recipe: 1:6 concentrate, extra-coarse, 18h steep, 1:2 dilution,
never squeeze grounds to avoid bitter oils.
"""

import os
import re
import sys

RECIPE = (
    "100g extra-coarse coffee + 600g cold water in jar; stir 10 sec, lid on, "
    "steep 18h room temp; filter slowly, never squeeze grounds "
    "(bitter oils live there); dilute 1:2 over ice."
)


def validate(text):
    if "\n" in text or "\r" in text:
        raise ValueError("recipe must be a single line")
    if text != text.strip():
        raise ValueError("recipe must not have leading/trailing spaces")
    if not text.strip():
        raise ValueError("recipe must not be blank")
    if not (1 <= len(text) <= 180):
        raise ValueError(f"recipe length {len(text)} outside 1-180")
    # Every element the brief demands, checked explicitly so a future
    # wording tweak cannot silently drop one.
    checks = [
        (r"\b100g\b.*\bcoffee\b", "exact coffee grams"),
        (r"\b600g\b.*\bwater\b", "exact water grams"),
        (r"extra-coarse", "grind cue"),
        (r"steep 18h", "steep time"),
        (r"dilute 1:2", "dilution ratio"),
        (r"never squeeze grounds", "bitterness secret"),
    ]
    for pattern, label in checks:
        if not re.search(pattern, text):
            raise ValueError(f"missing {label}: /{pattern}/")
    # Concentrate ratio sanity: 600g / 100g = 1:6, inside the 1:5-1:8 zone.
    coffee_g, water_g = 100, 600
    if not (5 <= water_g / coffee_g <= 8):
        raise ValueError("concentrate ratio outside sensible 1:5-1:8 zone")


def main():
    validate(RECIPE)
    out_path = "/output/entry.txt"
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(RECIPE + "\n")
    print(f"wrote {len(RECIPE)} chars to {out_path}")


if __name__ == "__main__":
    main()
