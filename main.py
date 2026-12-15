#!/usr/bin/env python3
"""Kitchen Perfumery: an original inspired-by recipe (public notes only).

Writes the single entry text to /output/entry.txt. The recipe is a 20.0 g
beginner batch: 3.00 g of fragrance oils (15%) in 17.00 g perfumer's
alcohol, so every amount is weighable on a 0.01 g kitchen scale and the
grams add up exactly.
"""
import os

# Revised draft: trimmed to the 800-character gate, kept the exact gram
# maths, and added kitchen-table specifics (label/date, no-flame warning).
ENTRY = """Jam-Pantry Dusk — inspired-by La Vie Est Belle, not its formula (20.0 g)
On a 0.01 g scale, weigh into a spray bottle: blackcurrant oil 0.30 g, pear oil 0.50 g, iris (orris) oil 0.25 g, jasmine oil 0.40 g, orange-blossom oil 0.35 g, praline oil 0.50 g, vanilla oil 0.35 g, patchouli oil 0.15 g, tonka oil 0.20 g (= 3.00 g scent), plus perfumer's alcohol 17.00 g.
Mix base first (praline, vanilla, patchouli, tonka), then heart (iris, jasmine, orange blossom), then top (blackcurrant, pear). Swirl 1 minute, add alcohol, cap, shake, label/date it. Keep from flames.
Macerate 14 days in a dark cupboard, shaking daily week one; rest 48 hours, test on paper. Still harsh? Wait 7 more days.
Patch test: one drop inside the elbow, wait 24 hours; don't wear it if redness or itching appears."""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
