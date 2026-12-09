"""Madam Moiselle perfume — a short DIY 'inspired by' recipe.

The entry program for the make.fun bounty "How to Make Madam Moiselle
Perfume". It writes one compact recipe to /output/entry.txt and prints
exactly the same text to stdout. Python 3.13 standard library only,
fully deterministic: no network, no randomness, no clock. The recipe
is squeezed into the gate's 280 characters by writing the proportions
as drop multipliers (top x2, heart and base x1) instead of repeating
"drop(s) each" three times, so all twelve public notes still fit.
"""

import os

ENTRY = (
    "Madam Moiselle dupe: 10ml alcohol. Top \u00d72 drops: orange, "
    "mandarin, bergamot, orange blossom. Heart \u00d71: Turkish rose, "
    "jasmine, ylang-ylang, mimosa. Base \u00d71: patchouli, white musk, "
    "vanilla, vetiver, tonka, opoponax. Shake, rest 4 wks dark, filter. "
    "Patch-test first; keep off eyes."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
