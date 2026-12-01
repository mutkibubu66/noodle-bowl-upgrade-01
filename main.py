#!/usr/bin/env python3
"""Miso-Butter Lime Noodles - One Pack, One Seriously Upgraded Bowl.

Writes one complete recipe to /output/entry.txt: a single pack of instant
noodles upgraded with a miso-butter broth, chicken, spinach, a soft-boiled
egg and toppings, with timed steps, two variations and three tips.

Stdlib only, no network. Output directory may be overridden with the
OUTPUT_DIR environment variable (the program/v1 harness uses /output).
"""

import os

TEXT = 'MISO-BUTTER LIME NOODLES — ONE PACK\nBroth: 1 pack instant noodles + its seasoning, 500 ml water, 1 tbsp white miso, 10 g butter, 1 tsp chilli crisp, 1 tsp lime juice.\nProtein: 60 g chicken thigh, sliced.\nVeg: 40 g baby spinach, 30 g spring onion, sliced.\nEgg: 1 large egg.\nToppings: 1 tsp toasted sesame seeds, 1 tsp fried garlic.\n1. Boil 500 ml water on high heat. 2. Add noodles + seasoning, cook 2 min on medium. 3. Stir in miso, butter, chilli crisp; add chicken, simmer 2 min. 4. Add spinach, cook 30 sec until wilted. 5. Soft-boil the egg separately 6 min, peel, halve. 6. Serve in a warm bowl; top with egg, spring onion, sesame, fried garlic and lime.\nVariations: swap chicken for 60 g firm tofu + 1 tsp peanut butter; swap lime for 1 tsp rice vinegar + 5 g grated ginger.\nTips: 1. Cook noodles 30 sec less than the pack says — they finish in the hot broth. 2. Stir miso in off the boil so it stays fragrant. 3. Eat at once; noodles drink broth fast, so keep a splash of hot water aside.'


def main() -> None:
    if not TEXT.strip() or not 1 <= len(TEXT) <= 1000:
        raise ValueError("TEXT must be non-blank and 1-1000 characters")
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT)
    with open(path, encoding="utf-8") as f:
        written = f.read()
    if written != TEXT:
        raise ValueError("entry.txt read-back differs from TEXT")


if __name__ == "__main__":
    main()
