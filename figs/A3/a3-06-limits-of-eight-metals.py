"""A3, Chapter 6, fig:flm-limits. The limits of eight metals in a plasma, and the guide values of four of them."""

import math

from _a3 import page
from _a3_06 import GUIDE, METALS, words
from _a3_numbers import PLASMA

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

H = 3.1
ORDER = sorted(PLASMA, key=lambda m: PLASMA[m][1])
assert round(GUIDE["Mn"] / PLASMA["Mn"][1]) == 36 == min(round(GUIDE[m] / PLASMA[m][1]) for m in GUIDE)


@figure("a3-06-limits-of-eight-metals", size=(FULL, H), aspect="auto", kind="graph",
        alt="Eight rows on a scale by powers of ten, in micrograms in a litre. The points for the limits go from 1.4 for manganese to 30 for calcium and magnesium. "
            "Guide values stand as short lines at 50 for manganese, 5,000 for zinc, 1,000 for copper and 300 for iron.")
def limits(c):
    page(c, FULL, H)
    f = ph.Frame(c, (0, 4), (0, 8), box=(2.6, 1.1, 12.7, 6.9))
    f.axes("", "", "", "", xticks=range(5), xticklabels=("1", "10", "100", "1{,}000", "10{,}000"), yticks=(), grid=True, over=(0.2, 0))
    for k, m in enumerate(ORDER):
        y, low = 7.5 - k, math.log10(PLASMA[m][1])
        words(c, 2.4, f(0, y)[1], METALS[m], pos="left")
        if m in GUIDE:
            up = math.log10(GUIDE[m])
            c.path([f(low, y), f(up, y)], color="muted", width=0.8, dash="dotted")
            c.segment(f(up, y - 0.32), f(up, y + 0.32), color="#B45309", width=2.4)
            words(c, f(up, y)[0] + 0.15, f(0, y)[1], f"{GUIDE[m]:,}", pos="right", color="#B45309")
        c.circle(f(low, y), 0.12, n=24, fill="#1D4ED8", color="#1D4ED8")
        words(c, f(low, y)[0] + 0.25, f(0, y)[1] + (0.24 if m in GUIDE else 0), f"{PLASMA[m][1]:g}", pos="right", color="#1D4ED8")
    c.circle((3.3, 7.45), 0.12, n=24, fill="#1D4ED8", color="#1D4ED8")
    words(c, 3.55, 7.45, "limit of the plasma", pos="right", color="#1D4ED8")
    c.segment((7.9, 7.25), (7.9, 7.65), color="#B45309", width=2.4)
    words(c, 8.1, 7.45, "guide value for taste and colour", pos="right", color="#B45309")
    words(c, 7.65, 0.3, "micrograms in a litre", color="mutedtext")
