"""P3, Chapter 7, fig:pot-tangent-two-amounts. The tangent rule on the volume of alcohol and water, the sag enlarged."""

import numpy as np
from _p3 import page
from _p3_07 import ALCOHOL, PURE_A, PURE_B, SAG, VM, WATER, X, rooms

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

COLOURS = "real"
VOLUME = "#6D28D9"
TIMES = 8
ROW = 44                                                      # percent by weight
BIG = (1 - X) * PURE_A + X * PURE_B + TIMES * SAG
VA, VB, V0 = rooms(ROW, 3)
XT = float(X[ROW])
# the tangent of the enlarged curve: its ends are the enlarged losses of room
END_A, END_B = PURE_A + TIMES * (VA - PURE_A), PURE_B + TIMES * (VB - PURE_B)
Y0 = (1 - XT) * END_A + XT * END_B
assert abs(Y0 - BIG[ROW]) < 0.05 and (round(XT, 2), round(VA, 1), round(VB, 1)) == (0.24, 17.5, 56.1)
assert (np.interp(X, [0, 1], [END_A, END_B]) - BIG).max() < 0.05     # it touches and does not cross where the curve is hollow


@figure("p3-07-tangent-two-amounts", size=(FULL, 3.4), kind="graph",
        alt="The volume of one mole of mixture against the mole fraction of alcohol, a sagging curve below a straight line. A "
            "ruler touches it at the mole fraction 0.24. At the left edge it reads the room of the water, 17.5, and at the right "
            "edge the room of the alcohol, 56.1. The pure liquids have 18.05 and 58.36.")
def ruler(c):
    page(c, FULL, 3.4)
    f = ph.Frame(c, (0, 1), (8, 62), box=(2.7, 0.9, 10.4, 7.7))
    f.axes(r"x_\mathrm{B}", "", "", "", xticks=[0, 0.2, 0.4, 0.6, 0.8, 1], yticks=[], over=0.0, grid=False)
    c.segment(f(1, 8), f(1, 62), width=0.8)
    c.path([f(0, PURE_A), f(1, PURE_B)], color="muted", width=0.8, dash="dashed")
    c.path([f(x, v) for x, v in zip(X, BIG, strict=True)], color=VOLUME, width=1.7)
    c.path([f(-0.03, END_A - 0.03 * (END_B - END_A)), f(1.03, END_B + 0.03 * (END_B - END_A))], color="ink", width=1.2)
    c.point(f(XT, Y0), r=2.8)
    c.segment(f(XT, 8), f(XT, Y0), color="muted", width=0.7, dash="dashed")
    c.text(f(XT, 8) + (0.1, 0.35), "0.24", pos="right", gap=2)
    for x, y, t, colour, pos in ((0, PURE_A, "pure water, 18.05", WATER, "left"), (0, END_A, f"$V_\\mathrm{{A}} = {VA:.1f}$", WATER, "left"),
                                 (1, PURE_B, "pure, 58.36", ALCOHOL, "right"), (1, END_B, f"$V_\\mathrm{{B}} = {VB:.1f}$", ALCOHOL, "right")):
        c.point(f(x, y), r=2.4, color=colour)
        c.text(f(x, y), t, pos=pos, color=colour, gap=7)
    c.text(f(0.47, 24), "one mole of mixture", color=VOLUME, pos="right", gap=0)
    c.text(f(0.47, 19.5), "sag drawn 8 times too large", color="mutedtext", pos="right", gap=0)
    c.text(f(0, 62) + (0, 0.4), "volume, cm³/mol")
