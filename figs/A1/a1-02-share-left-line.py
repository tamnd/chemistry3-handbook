"""A1, Chapter 2, fig:sep-share-left. The share of the salt that is left after n washes with 20 mL, by tens, for a film of 6 mL and one of 2 mL."""

import math

from _a1_02 import ANALYTE, STRUT, TITRANT, page

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

H = 2.7
V = 20


def left(n, r):
    return r / V * (r / (r + V)) ** (n - 1)


assert round(left(3, 6), 3) == 0.016 and round(math.log10(6 / 26), 2) == -0.64
assert min(n for n in range(1, 9) if left(n, 6) <= 0.01) == 4 and min(n for n in range(1, 9) if left(n, 2) <= 0.01) == 2


@figure("a1-02-share-left-line", size=(FULL, H), aspect="auto", kind="graph",
        alt="The share that is left, on a scale by tens, against the number of washes from 1 to 5. For a film of 6 millilitres the points are 30, 6.9, 1.6, 0.37 and 0.085 percent, on a "
            "straight falling line. For a film of 2 millilitres they are 10, 0.91 and 0.083 percent, on a steeper one. A dashed line marks 1 percent.")
def lines_(c):
    page(c, FULL, H)
    f = ph.Frame(c, (0.5, 5.5), (-1.55, 2), box=(1.6, 1.05, 12.4, 6.1))
    f.axes("", "", "", "", xticks=(1, 2, 3, 4, 5), yticks=(-1, 0, 1, 2), yticklabels=("0.1", "1", "10", "100"), grid=True)
    c.text((1.75, 6.5), STRUT + "left behind, \\%", pos="right", color="mutedtext")
    c.text((7.0, 0.25), STRUT + "number of washes with 20 mL", color="mutedtext")
    c.segment(f(0.5, 0), f(5.5, 0), color="muted", width=1.3, dash="dashed")
    c.text(f(5.45, 0.05), STRUT + "goal: 99 \\% through", pos="above left", color="mutedtext")
    for r, colour, last in ((6, ANALYTE, 5), (2, TITRANT, 3)):
        def y(n, r=r):
            return math.log10(100 * left(n, r))

        c.segment(f(1, y(1)), f(last, y(last)), color=colour, width=1.7)
        for n in range(1, last + 1):
            p = f(n, y(n))
            c.circle(p, 0.12, n=24, fill=colour, color="white", width=0.8)
            v = 100 * left(n, r)
            c.text((p[0] + (0.1 if r == 6 else -0.1), p[1] + 0.02), STRUT + f"{v:.2g}", pos="above right" if r == 6 else "below left", color=colour)
    c.text(f(1.55, 1.42), STRUT + "film of 6 mL", pos="right", color=ANALYTE)
    c.text(f(2.32, -0.85), STRUT + "film of 2 mL", pos="left", color=TITRANT)
