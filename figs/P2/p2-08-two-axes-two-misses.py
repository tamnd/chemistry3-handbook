"""P2, Chapter 8, fig:pro-two-axes-two-misses. What a straight line misses: pKa against the temperature, and ln Ka against 1/T."""

import numpy as np
from _p2_08 import ACID, BASE
from _p2_08_bates import DEG, LN10, PKA, REST

from chb.figlib import FULL, figure
from chb.figlib import physics as pl

DIRECT = 1000 * (PKA - np.polyval(np.polyfit(DEG, PKA, 1), DEG))      # in thousandths of pKa
INVERSE = -1000 * REST / LN10
assert round(max(abs(DIRECT))) == 39 and 1.9 < max(abs(INVERSE)) < 2.1


@figure("p2-08-two-axes-two-misses", size=(FULL, 2.3), kind="graph",
        alt="The distance of eleven points from a straight line, against the temperature. For pKa against the temperature the distances make a "
            "bowl: up to 39 thousandths above the line at both ends and 26 below it in the middle. For the logarithm of the constant against 1/T "
            "the distances are 2 thousandths at most and lie on the zero line in this scale.")
def two_axes_two_misses(c):
    f = pl.Frame(c, (0, 50), (-30, 45), box=(0, 0, 13.2, 7.4))
    f.axes(r"\theta", "", r"^\circ\mathrm{C}", "", xticks=range(0, 51, 10), yticks=(-20, 0, 20, 40), over=0.3)
    c.text((0.3, 8.1), "miss, in thousandths of p$K_\\mathrm{a}$", pos="right", gap=0)
    c.segment(f(0, 0), f(50, 0), color="ink", width=0.8)
    for y, colour in ((DIRECT, ACID), (INVERSE, BASE)):
        c.path(f.pts(DEG, y), color=colour, width=0.9)
        c.points(f.pts(DEG, y), color=colour, r=2.5)
    c.text((14.0, 6.4), r"p$K_\mathrm{a}$ against $\theta$", pos="right", gap=0, color=ACID)
    c.text((14.0, 5.5), "a bowl, up to 39", pos="right", gap=0, color=ACID)
    c.text((14.0, 3.4), r"$\ln K_\mathrm{a}$ against $1/T$", pos="right", gap=0, color=BASE)
    c.text((14.0, 2.5), "2 at most", pos="right", gap=0, color=BASE)
