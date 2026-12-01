#!/usr/bin/env python3
"""Smoky Miso-Butter Bowl: one pack of instant noodles, seriously upgraded.

Writes the complete recipe to /output/entry.txt for the make.fun bounty
"One Pack, One Seriously Upgraded Bowl" (judged-artifact, program/v1).

The recipe is a single text of 999 characters: exact amounts for the broth
boost, protein, vegetables, egg and toppings, timed cooking steps with heat
levels, two variations and three tips for a rich, balanced, non-soggy bowl.
"""

import os

RECIPE = """SMOKY MISO-BUTTER BOWL - one pack

BROTH: flavour sachet + 1 tsp white miso + 10 g butter + 1 tsp chilli crisp + 1/2 lime, juiced.
PROTEIN: 1 egg, soft-boiled 6.5 min; 40 g chicken, shredded.
VEG: 3 tbsp peas + 3 tbsp corn + 1 spring onion, sliced.
TOPPINGS: a pinch of dry noodles fried crisp in 1 tsp oil on high, 30 sec; 1 tsp sesame seeds.

COOK: 1. Boil 500 ml water; cook the egg 6.5 min, lift out, then cook noodles 2 min on high, 1 min short of the pack. 2. Whisk sachet, miso, butter with 3 tbsp hot water in a bowl; stir in lime, chilli crisp. 3. Drain noodles, toss in, loosen with cooking water. 4. Top with halved egg, chicken, peas, corn, onion, crunch, sesame.

VARIATIONS: (1) Spicy peanut: peanut butter instead of butter, double chilli crisp. (2) Breakfast: 2 rashers bacon, fried crisp, instead of chicken.

TIPS: (1) Undercook noodles; they finish in hot broth, stay springy, never soggy. (2) Add lime last; acid added early turns flat. (3) Eat in 10 min, while the crunch lasts."""

OUTPUT_PATH = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")


def main() -> None:
    text = RECIPE.strip()
    if not (1 <= len(text) <= 1000):
        raise ValueError(f"entry must be 1-1000 characters, got {len(text)}")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"Wrote {len(text)} characters to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
