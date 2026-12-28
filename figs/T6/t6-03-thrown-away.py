"""T6, Chapter 3, fig:sel-thrown-away. What the two plants throw away for one mole of B."""

import math

from _t6 import A, FILL, page, plot, rect, says, tint, words
from _t6_03 import BEST, COAL, hillx, same

from chb.figlib import FULL, figure


@figure("t6-03-thrown-away", size=(FULL, 2.2), kind="graph",
        alt="Two horizontal bars. Stop at the top: 0.19 mol of C and 0.10 mol of A, together 0.29. Stop at half with a way back: "
            "0.04 mol of C.")
def views(c):
    page(c, FULL, 2.2)
    x1 = 1 - math.exp(-BEST)
    rows = [(["stop at the top"], (x1 - hillx(x1)) / hillx(x1), (1 - x1) / hillx(x1)), (["stop at half,", "A goes back"], (0.5 - hillx(0.5)) / hillx(0.5), 0.0)]
    at = plot(c, (3.2, 1.3, 12.2, 4.4), (0, 0.3), (0, 2), (0, 0.1, 0.2, 0.3), (), "mol thrown away for one mole of B", "")
    for y, (name, vc, va) in zip((1.45, 0.5), rows):
        for a, b, ink in ((0, vc, COAL), (vc, vc + va, A)):
            if b - a > 0:
                (x0, y0), (x2, y2) = at(a, y - 0.3), at(b, y + 0.3)
                rect(c, x0, y0, x2, y2, colour=ink, width=1.2, fill=tint(ink, 0.5), layer=FILL)
                words(c, (x0 + x2) / 2 if b - a > 0.05 else x2 + 0.75, (y0 + y2) / 2, f"{b - a:.2f} " + ("C" if ink == COAL else "A"), colour="ink")
        words(c, 0.2, at(0, y)[1], name, pos="right", gap=0)
    same(sum(rows[0][1:]), 0.29, 2)
    says(c, 13.2, 5.2, r"computed, $k_2/k_1 = 0.1$")
