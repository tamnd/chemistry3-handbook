"""E1, Chapter 14, fig:day-grams. Eight amounts of one day on a line where each step is a factor of ten."""

import math

from _e1 import page
from _e1_14 import say

from chb.figlib import FULL, figure, tint

ROWS = (("laundry powder, one family", 36000, "36 g"), ("baking soda for one cake", 5000, "5 g"), ("active part of one headache tablet", 300, "300 mg"), ("caffeine in two cups of coffee", 180, "180 mg"),
        ("limescale in the kettle", 110, "110 mg"), ("vitamin C in a glass of juice", 92, "92 mg"), ("conditioner that stays on the hair", 6, "6 mg"), ("fluoride on the brush", 0.36, "0.36 mg"))
assert round(ROWS[0][1] / ROWS[-1][1], -3) == 100000


@figure("e1-14-grams-of-a-day", size=(FULL, 2.55), kind="graph",
        alt="Eight dots on a scale of milligrams where each line is ten times the one before. Laundry powder for one family 36 g, baking soda for a cake 5 g, a headache tablet 300 mg, "
            "caffeine in two cups 180 mg, limescale in the kettle 110 mg, vitamin C in a glass of juice 92 mg, conditioner on the hair 6 mg, fluoride on the brush 0.36 mg.")
def grams(c):
    page(c, FULL, 2.55)
    x0, dx, y0, dy = 6.0, 1.05, 0.95, 0.66
    def at(v):
        return x0 + dx * (math.log10(v) + 1)
    for p in range(-1, 6):
        x = at(10.0**p)
        c.segment((x, y0 - 0.35), (x, y0 + 7 * dy + 0.3), color=tint("#6B7280", 0.6), width=0.6)
        if p % 2 == 1 or p == 5:
            say(c, x, y0 - 0.65, {-1: "0.1 mg", 1: "10 mg", 3: "1 g", 5: "100 g"}[p], "muted")
    for k, (name, v, words) in enumerate(ROWS):
        y = y0 + (7 - k) * dy
        say(c, 5.75, y, name, pos="left")
        c.segment((x0, y), (at(v), y), color=tint("#0F6868", 0.5), width=1.6)
        c.circle((at(v), y), 0.14, color="white", width=0.8, fill="#0F6868")
        say(c, at(v) + 0.25, y, words, "#0F6868", "right")
