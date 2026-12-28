"""T6, Chapter 2, fig:rfd-difference-eats-digits. Two readings of 1.00 and 0.90 with an error of 0.01 each, and their difference of 0.10 with 0.014, all on one scale."""

import math

from _t6 import TANK, WRONG, mol, page, plot, says, words
from _t6_02 import bar, readings, same, whisker

from chb.figlib import FULL, figure


@figure("t6-02-difference-eats-digits", size=(FULL, 2.5), kind="graph",
        alt="Three horizontal bars on one scale. The inlet reads 1.00 and the outlet 0.90, each with a small whisker of 0.01. The "
            "difference is a short bar of 0.10 with a whisker of 0.014, which is a large part of it.")
def views(c):
    page(c, FULL, 2.5)
    at = plot(c, (3.0, 1.7, 12.7, 5.7), (0, 1.1), (0, 3), (0, 0.2, 0.4, 0.6, 0.8, 1.0), (), "concentration, mol/L", tick=lambda v: f"{v:.1f}")
    e = math.hypot(0.01, 0.01)
    same(e / 0.1, 0.14, 2)
    for k, (name, v, d, ink, t) in enumerate((("inlet", 1.00, 0.01, TANK, "1 percent"), ("outlet", 0.90, 0.01, TANK, "1 percent"), ("difference", 0.10, e, WRONG, "14 percent of the difference"))):
        y = 2.55 - k
        (x0, y0), (x1, y1) = at(0, y - 0.28), at(v, y + 0.28)
        bar(c, x0, y0, x1, y1, ink)
        whisker(c, at(v - d, y), at(v + d, y), r=0.18)
        words(c, x0 - 0.2, (y0 + y1) / 2, name, pos="left")
        if k < 2:
            words(c, (x0 + x1) / 2, (y0 + y1) / 2, t)
        else:
            words(c, *at(v + d + 0.02, y), t, pos="right", colour=WRONG)
    says(c, 13.2, 0.35, "invented readings, error 0.01 each")
