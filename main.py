"""Donut Duel entry: writes one chocolate-glazed donut recipe to entry.txt.

Run with python3 main.py. The recipe lands in
$MAKEFUN_OUTPUT_DIR/entry.txt (or /output/entry.txt by default).
Fixed text only: no network, no randomness, no model call, same output
on every run.
"""

import os

ENTRY = """CHOCOLATE-GLAZED YEAST DONUTS - 12 donuts

DOUGH: 480 g bread flour, 30 g cocoa powder, 8 g instant yeast, 70 g sugar, 8 g salt, 240 ml warm milk (38 C), 2 egg yolks, 50 g soft butter.
1. Whisk flour, cocoa, yeast, sugar and salt in a big bowl.
2. Warm the milk to 38 C, whisk in the yolks, then pour into the bowl and stir.
3. Stir to a sticky dough and rest 10 min. Knead in the butter, 8 min, until smooth and shiny.
4. Cover and rise 60 min until doubled.
5. Roll 1.5 cm thick. Cut 9 cm rings with a 3 cm hole. Rest 15 min so the rings relax and hold their shape.
6. Proof 30 min until puffy. Fry at 180 C, 60 sec per side, until dark with crisp edges. Drain 2 min on a rack.
GLAZE: 150 g dark chocolate, 40 g butter, 1 tbsp golden syrup, pinch of salt. Melt together and stir glossy; dip the tops, scatter sprinkles, set 10 min.
TIP: fry one tester first - pale inside means the oil is too hot, greasy outside means too cool."""

assert ENTRY.strip(), "entry must not be empty"
assert len(ENTRY) <= 1000, "entry over 1000 chars: %d" % len(ENTRY)
ENTRY.encode("utf-8")


def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    target = os.path.join(out, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    print("entry written to %s, %d chars" % (target, len(ENTRY)))


if __name__ == "__main__":
    main()
