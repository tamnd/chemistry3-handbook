"""F1, Chapter 2, fig:lgs-two-bases. One ruler with the decimal logarithm along one edge and the natural one along the other."""

import math

from _f1_02 import BLUE, GREEN, RED, comma

from chb.figlib import FULL, figure, tint


@figure("f1-02-two-bases", size=(FULL, 1.75), kind="graph",
        alt="A ruler. The numbers 1, 10, 100 and 1,000 stand above it. Its upper edge has the decimal logarithm, 0 to 3, and its lower edge "
            "has the natural logarithm, 0 to 6, with marks that are 2.303 times as close. The 1 above stands over 2.303 below.")
def two_bases(c):
    unit, lo, hi = 6.0, 1.3, 3.7
    c.polygon([(-0.8, lo), (19.0, lo), (19.0, hi), (-0.8, hi)], fill=tint("#D8B66A", 0.75), color="ink", width=1.0)
    for i in range(31):
        c.segment((unit * i / 10, hi), (unit * i / 10, hi - (0.6 if i % 10 == 0 else 0.3)), color=GREEN, width=1.1 if i % 10 == 0 else 0.6)
        if i % 10 == 0:
            c.label((unit * i / 10, hi - 0.6), str(i // 10), pos="below", gap=2, color=GREEN)
            c.label((unit * i / 10, 5.2), comma(10 ** (i // 10)), pos="center")
            c.construction((unit * i / 10, hi + 0.2), (unit * i / 10, 4.75))
    small = unit / math.log(10)
    for i in range(70):
        c.segment((small * i / 10, lo), (small * i / 10, lo + (0.6 if i % 10 == 0 else 0.3)), color=BLUE, width=1.1 if i % 10 == 0 else 0.6)
        if i % 10 == 0:
            c.label((small * i / 10, lo), str(i // 10), pos="below", gap=4, color=BLUE)
    c.segment((unit, hi - 1.35), (unit, lo), color=RED, width=1.0, dash="dashed")
    c.label((unit, lo - 1.15), "2.303", pos="center", color=RED)
    c.label((-1.2, hi - 0.5), r"\log_{10} x", pos="left", gap=0, color=GREEN)
    c.label((-1.2, lo + 0.5), r"\ln x", pos="left", gap=0, color=BLUE)
    c.label((-1.2, 5.2), "x", pos="left", gap=0)
