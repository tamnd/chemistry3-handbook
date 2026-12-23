"""P3, Chapter 7, fig:pot-two-partial-volumes. The rooms of water and alcohol in their mixtures at 20 °C."""

import numpy as np
from _p3 import page
from _p3_07 import ALCOHOL, PURE_A, PURE_B, WATER, X, rooms

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

COLOURS = "real"
HALF = 2
ROWS = range(1, 98)
VA = np.array([rooms(i, HALF)[0] for i in ROWS])
VB = np.array([rooms(i, HALF)[1] for i in ROWS])
XS = X[1:98]
assert round(VB.min(), 1) == 52.5 and 0.05 < XS[VB.argmin()] < 0.09
assert abs(XS[VA.argmax()] - XS[VB.argmin()]) < 0.02
assert abs(np.interp(0.5, XS, VA) - 16.7) < 0.1 and abs(np.interp(0.5, XS, VB) - 57.5) < 0.1


@figure("p3-07-two-partial-volumes", size=(FULL, 3.6), kind="graph",
        alt="Two panels over the mole fraction of alcohol. Above, the room of a mole of alcohol: near 55 cubic centimetres in "
            "much water, down to 52.5 at the mole fraction 0.07, then up to 58.4. Below, the room of a mole of water: 18.05, "
            "a small rise at 0.07, then down to about 14 in nearly pure alcohol. Dashed lines mark the pure liquids.")
def two(c):
    page(c, FULL, 3.6)
    ticks = [0, 0.2, 0.4, 0.6, 0.8, 1]
    top = ph.Frame(c, (0, 1), (52, 59), box=(1.2, 4.9, 11.3, 8.4))
    top.axes("", "", "", "", xticks=ticks, yticks=[52, 54, 56, 58], over=0.1)
    low = ph.Frame(c, (0, 1), (13, 19), box=(1.2, 0.85, 11.3, 3.85))
    low.axes(r"x_\mathrm{B}", "", "", "", xticks=ticks, yticks=[14, 16, 18], over=0.1)
    for f, a, b in ((top, 52, 59), (low, 13, 19)):
        c.segment(f(XS[VB.argmin()], a), f(XS[VB.argmin()], b), color="muted", width=0.7, dash="dotted")
    for f, pure, v, colour, name, y, at in ((top, PURE_B, VB, ALCOHOL, "alcohol", 59, 55.2), (low, PURE_A, VA, WATER, "water", 19, 14.5)):
        c.segment(f(0, pure), f(1, pure), color=colour, width=0.9, dash="dashed")
        c.path([f(a, b) for a, b in zip(XS, v, strict=True)], color=colour, width=1.7, smooth=True)
        letter = "B" if name == "alcohol" else "A"
        c.text(f(0, y) + (0.12, 0.3), f"$V_\\mathrm{{{letter}}}$ in cm³/mol", pos="right", gap=2)
        c.text(f(0.45, at), f"room of one mole of {name}", pos="right", color=colour)
    c.text(top(0.99, PURE_B), "pure alcohol 58.36", pos="above left", color=ALCOHOL, gap=1, size="footnotesize")
    c.text(low(0.99, PURE_A), "pure water 18.05", pos="above left", color=WATER, gap=1, size="footnotesize")
