"""P4, Chapter 14, fig:osc-all-ways. Starts inside and outside come to one loop."""

import math

from _p4_14 import BACK, GREY, HIDDEN, WIDE, frame, noyes, page, trace

from chb.figlib import figure

LOOP = [r for r in noyes(1.0, 0.0396, 0.3, 25) if r[0] > 15]
STARTS = ((0.06, 0.05), (0.5, 0.45), (0.0012, 0.42), (0.6, 0.012))


@figure("p4-14-all-ways-reach", size=(WIDE, 3.0), kind="graph",
        alt="A map with the signal z to the right and the helper x upwards on a scale of powers of ten. One strong loop with the shape of a flag. Four "
            "thin ways start at four marked points, one inside the loop and three outside, and each of them runs into the loop and stays on it.")
def ways(c):
    page(c, WIDE, 3.0)
    f = frame(c, (0, 0.5), (-3.5, 0.2), (1.7, 1.0, 9.8, 7.1))
    f.axes("\\text{signal } z", "\\text{helper } x", "", "", xticks=(0, 0.1, 0.2, 0.3, 0.4, 0.5), yticks=(-3, -2, -1, 0),
           yticklabels=["0.001", "0.01", "0.1", "1"], over=0.2)
    trace(c, f, [r[2] for r in LOOP], [math.log10(r[1]) for r in LOOP], color=HIDDEN, width=2.0)
    for x, z in STARTS:
        run = noyes(1.0, x, z, 1.6)
        trace(c, f, [r[2] for r in run], [math.log10(r[1]) for r in run], color=GREY, width=0.9)
        c.point(f(z, math.log10(x)), color=BACK, r=2.6)
    c.point(f(0.0396, math.log10(0.0396)), r=2.2, hollow=True)
    c.text(f(0.0396, math.log10(0.0396)), "rest", pos="right", gap=5)
