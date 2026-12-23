"""A1, Chapter 2, fig:sep-check-99. The lines of two filters, with f = 0.08 and f = 0.30, and the goal of 1 percent."""

import math

from _a1_02 import ANALYTE, STRUT, TITRANT, page

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

H = 2.35
SHARE = {"A": 0.08, "B": 0.30}
assert [min(n for n in range(1, 9) if s ** n <= 0.01) for s in SHARE.values()] == [2, 4]


@figure("a1-02-check-washes-for-99", size=(FULL, H), aspect="auto", kind="graph",
        alt="The share that is left, on a scale by tens, against the number of washes from 0 to 5. Filter A goes 100, 8, 0.64 percent. Filter B goes 100, 30, 9, 2.7, 0.81, 0.24 percent. "
            "A dashed line marks 1 percent.")
def check(c):
    page(c, FULL, H)
    f = ph.Frame(c, (0, 5.4), (-1, 2), box=(1.6, 1.05, 12.4, 5.3))
    f.axes("", "", "", "", xticks=(0, 1, 2, 3, 4, 5), yticks=(-1, 0, 1, 2), yticklabels=("0.1", "1", "10", "100"), grid=True)
    c.text((1.75, 5.65), STRUT + "left behind, \\%", pos="right", color="mutedtext")
    c.text((7.0, 0.25), STRUT + "number of washes", color="mutedtext")
    c.segment(f(0, 0), f(5.4, 0), color="muted", width=1.3, dash="dashed")
    for (name, s), colour, last in zip(SHARE.items(), (TITRANT, ANALYTE), (2, 5), strict=True):
        c.segment(f(0, 2), f(last, 2 + last * math.log10(s)), color=colour, width=1.7)
        for n in range(last + 1):
            c.circle(f(n, 2 + n * math.log10(s)), 0.12, n=24, fill=colour, color="white", width=0.8)
        p = f(1.35, 2 + 1.35 * math.log10(s))
        c.text((p[0] + (0.15 if name == "B" else -0.15), p[1]), STRUT + f"filter {name}", pos="above right" if name == "B" else "left", color=colour)
