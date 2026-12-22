"""F2, Chapter 7, fig:cry-three-views. A crystal in its syrup: the glass, the molecules at the face, and the two rates."""

import importlib
import math

from _f2_07 import DEEP, GOOD, PALE, PUSH, STEEL, WATER, tint
from _f2_07_curves import SUGAR_COLOUR

from chb.figlib import FULL, figure
from chb.figlib import chem as ch

_seed = importlib.import_module("f2-07-seed-in-the-syrup")
tile, place = _seed.tile, _seed.place


@figure("f2-07-three-views-crystal", size=(FULL, 2.5), panels=3, kind="three-views",
        alt="Three views. What you see: a jar of clear syrup with one large crystal on the ground. What the particles do: a wall of ordered six-sided tiles; one tile arrives and another one leaves. "
            "What the symbols say: sugar in water and solid sugar with arrows in both directions; more than the limit, it grows; at the limit, both are equal; less, it dissolves.")
def three(see, do, symbols):
    ch.three_views(see, do, symbols, 8.4)
    see.path([(2.2, 0.8), (7.8, 0.8), (7.8, 6.2), (2.2, 6.2)], closed=True, color=None, fill=tint(SUGAR_COLOUR, 0.86))
    see.segment((2.2, 6.2), (7.8, 6.2), color=SUGAR_COLOUR, width=0.8)
    see.path([(2.0, 7.6), (2.2, 7.4), (2.2, 0.8), (7.8, 0.8), (7.8, 7.4), (8.0, 7.6)], color=STEEL, width=1.4)
    see.path([(3.7, 0.95), (6.1, 0.95), (6.7, 1.9), (6.0, 3.0), (3.9, 3.0), (3.2, 1.9)], closed=True, fill="white", width=0.9)
    see.path([(3.7, 0.95), (4.2, 1.9), (3.9, 3.0)], width=0.7)
    see.path([(6.1, 0.95), (5.6, 1.9), (6.0, 3.0)], width=0.7)
    see.segment((4.2, 1.9), (5.6, 1.9), width=0.7)
    do.polygon([(0.1, 0.1), (9.9, 0.1), (9.9, 8.3), (0.1, 8.3)], fill=PALE, color=None)
    at = (0.75, 0.7)
    for j, row in enumerate((range(0, 10), range(0, 10), range(0, 9), range(0, 6), range(0, 5))):
        for i in row:
            tile(do, place(at, i, j), 0, 0.45)
    comes, goes = place(at, 6, 3), (7.6, 5.4)
    do.path([(comes[0] + 0.45 * math.cos(math.radians(60 * k + 30)), comes[1] + 0.45 * math.sin(math.radians(60 * k + 30))) for k in range(6)], closed=True, color=GOOD, width=0.9, dash="dashed")
    tile(do, goes, 15, 0.8)
    do.arrow((7.35, 4.8), (comes[0] + 0.25, comes[1] + 0.45), color=GOOD, width=1.5)
    tile(do, (2.6, 6.4), 35, 0.8)
    do.arrow((2.4, 4.3), (2.55, 5.7), color=PUSH, width=1.5)
    for p, t in (((5.2, 7.2), 10), ((9.0, 7.3), 40), ((0.9, 7.4), 25)):
        tile(do, p, t, 0.8)
    symbols.text((5, 7.3), "dissolved sugar", gap=0)
    symbols.arrow((4.5, 6.6), (4.5, 5.3), color=GOOD, width=1.5)
    symbols.arrow((5.5, 5.3), (5.5, 6.6), color=PUSH, width=1.5)
    symbols.text((5, 4.6), "crystal", gap=0)
    for y, line in ((3.0, "over the limit: it grows"), (1.9, "at the limit: it stays"), (0.8, "under it: it dissolves")):
        symbols.text((5, y), line, gap=0, size="small")
