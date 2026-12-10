#!/usr/bin/env python3
"""Donut Duel: Recipes Go Head to Head — entry program.

Writes one complete donut recipe to /output/entry.txt (via
MAKEFUN_OUTPUT_DIR, default /output). Deterministic: no network, no
randomness, no model call — the recipe is a single string constant.
"""

import os

RECIPE = """BROWN-BUTTER VANILLA-GLAZED DONUTS - 12 donuts

DOUGH: 500 g bread flour, 7 g instant yeast, 60 g sugar, 8 g salt, 250 ml warm milk (38 C), 1 egg, 40 g brown butter (see step 1).
1. Brown the butter: melt 40 g butter, 3 min, until amber and nutty; cool 10 min.
2. Whisk flour, yeast, sugar, salt. Add milk, egg and butter; mix to a shaggy dough, rest 10 min.
3. Knead 8-10 min until smooth and elastic. Cover; rise 60-90 min until doubled.
4. Roll 1.5 cm thick. Cut 8 cm rings with a 3 cm hole. Rest 10 min.
5. Proof 30-40 min until puffy and jiggling.
6. Fry at 175 C, 60-90 sec per side, until deep golden. Drain 2 min on a rack.
GLAZE: 120 g icing sugar, 2 tbsp milk, 1/2 tsp vanilla, pinch of salt. Whisk smooth; dip warm donuts, set 10 min.
TIP: hold oil at 175 C - cooler oil soaks in greasy, hotter burns outside while raw inside."""

# Entry gate: UTF-8 text, 1-1000 characters, not only whitespace.
assert RECIPE.strip(), "recipe must not be empty"
assert len(RECIPE) <= 1000, f"recipe too long: {len(RECIPE)} chars"
RECIPE.encode("utf-8")  # raises if the entry is not valid UTF-8


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(RECIPE)
    print(f"wrote {path} ({len(RECIPE)} chars)")


if __name__ == "__main__":
    main()
