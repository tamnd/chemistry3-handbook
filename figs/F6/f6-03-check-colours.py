"""F6, Chapter 3, fig:scp-which-colours. Five clear liquids in five glasses that look the same, for chk:scp-which-colours."""

import itertools

from _f6_03 import FULL, W, canvas, card, figure, glass, say

LIQUIDS = {"vinegar": "red", "lemon juice": "red", "water": "violet", "sugar in water": "violet", "baking soda in water": "blue"}
assert sum(len({LIQUIDS[x] for x in three}) == 3 for three in itertools.combinations(LIQUIDS, 3)) == 4


@figure("f6-03-check-colours", size=(FULL, 1.75), aspect="auto", kind="drawing",
        alt="Five glasses with a clear liquid that all look the same. A list under them, in the order of the letters and not of the glasses: baking soda in water, lemon juice, sugar in water, vinegar, water.")
def five(c):
    canvas(c, FULL, 1.75)
    for k in range(5):
        x = 0.1 + (W - 0.2) * (k + 0.5) / 5
        glass(c, x, 1.6, 1.25, 2.5, 1.6, k=0.88)
        say(c, x, 2.3, "?", size="Large")
    card(c, 0.1, 0.1, W - 0.1, 1.15)
    say(c, W / 2, 0.83, "In them, in some other order:")
    say(c, W / 2, 0.38, ", ".join(sorted(LIQUIDS)) + ".")
