"""F2, Chapter 13, fig:was-three-views. A blue solution before and after ten times the volume, in three views."""

import math

from _f2_13 import BLUE, GOOD, WATER, beaker, tint

from chb.figlib import FULL, figure
from chb.figlib import chem as ch

COLOURS = "real"


@figure("f2-13-three-views-dilution", size=(FULL, 2.3), panels=3, kind="three-views",
        alt="Three views. What you see: a small beaker with a dark blue liquid and a large one with a pale blue liquid. What the particles do: two windows of the same size; the first has "
            "20 blue dots in it, the second 2. What the symbols say: concentration times volume, 0.10 times 1 equals 0.010 times 10, and both are 0.10 mole.")
def views(see, do, symbols):
    ch.three_views(see, do, symbols, 8.4)
    beaker(see, 2.0, 1.5, 1.7, 2.0, 0.6, BLUE, 0.25)
    beaker(see, 6.8, 1.5, 4.0, 4.9, 0.72, BLUE, 0.82)
    see.text((2.0, 0.85), "1 L", gap=0, size="small")
    see.text((6.8, 0.85), "10 L", gap=0, size="small")
    for x, n, k, name in ((2.6, 20, 0.6, "before"), (7.4, 2, 0.93, "after")):
        do.circle((x, 4.3), 2.15, fill=tint(BLUE, k), color=WATER, width=0.8)
        for i in range(n):
            r, t = 1.85 * ((i + 0.6) / n) ** 0.5, i * 2.39996 + 0.5
            do.circle((x + r * math.cos(t), 4.3 + r * math.sin(t)), 0.17, fill=BLUE, color=None)
        do.text((x, 1.4), name, gap=0, size="small")
    symbols.text((5, 6.4), "$n = cV$", gap=0)
    symbols.text((5, 4.6), r"$0.10 \cdot 1 = 0.10$", gap=0, color=BLUE)
    symbols.text((5, 3.2), r"$0.010 \cdot 10 = 0.10$", gap=0, color=WATER)
    symbols.text((5, 1.5), "0.10 mol, twice", gap=0, size="small", color=GOOD)
