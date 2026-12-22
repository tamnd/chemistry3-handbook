"""F2, Chapter 7, fig:cry-check-which-wash. Three ways to use 30 g of water for a wash: the dirt that is left and the product that is lost."""

import importlib

from _f2_07 import tint
from _f2_07_clean import DIRT, PRODUCT

from chb.figlib import WIDE, figure

_w = importlib.import_module("f2-07-wash-or-lose")
WAYS = [("1 × 30 g, 0 °C", 1, 30.0, 0), ("3 × 10 g, 0 °C", 3, 10.0, 0), ("3 × 10 g, 25 °C", 3, 10.0, 25)]
LEFT = [_w.dirt(n, g) for _, n, g, _ in WAYS]
LOST = [100 - _w.product(n, t, g) for _, n, g, t in WAYS]
assert [round(x, 1) for x in LEFT] == [9.1, 1.2, 1.2] and [round(x, 1) for x in LOST] == [2.7, 2.7, 5.4]


@figure("f2-07-check-which-wash", size=(WIDE, 2.4), kind="graph",
        alt="Three pairs of horizontal bars. Once 30 grams at 0 degrees: 9.1 percent of the dirt left, 2.7 percent of the product lost. Three times 10 grams at 0 degrees: 1.2 percent left, "
            "2.7 percent lost. Three times 10 grams at 25 degrees: 1.2 percent left, 5.4 percent lost.")
def ways(c):
    c.view(-5.0, 14.6, -0.6, 9.4)
    k = 1.0
    for i, (words, _, _, _) in enumerate(WAYS):
        y = 6.6 - 3.0 * i
        c.text((-0.35, y + 0.95), words, pos="left", gap=0)
        for z, x, dark, tail in ((y + 1.0, LEFT[i], True, "of the dirt is left"), (y, LOST[i], False, "of the product is lost")):
            c.path([(0, z), (k * x, z), (k * x, z + 0.9), (0, z + 0.9)], closed=True, fill=DIRT if dark else tint(PRODUCT, 0.55), color=DIRT if dark else PRODUCT, width=0.8)
            c.text((k * x + 0.25, z + 0.45), f"{x:.1f} \\% " + (tail if i == 0 else ""), pos="right", gap=0, size="small")
    c.segment((0, 0.2), (0, 9.0), width=1.0)
