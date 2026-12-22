"""F1, Chapter 11, fig:cha-parabola. The chances of 100 coins with the bell curve, and their logarithms with the parabola."""

import math

from _f1_11 import HEAVY, LIGHT
from _f1_11b import COINS100, bars
from _f1_11e import bell

from chb.figlib import FULL, figure, tint
from chb.figlib import physics as pl


@figure("f1-11-parabola", size=(FULL, 2.4), aspect="auto", panels=2, share=False, kind="graph",
        alt="Left: bars for 30 to 70 heads of 100 coins, and a smooth bell curve that goes through their tops. Right: the logarithm of each chance divided by "
            "the largest one, as points. They lie on a parabola that opens downward, and only beyond 15 heads from the middle they fall a little below it.")
def parabola(a, b):
    a.caption = "the chances"
    pl.plot_frame(a, -21, 21, 0, 0.088, x="j", y=r"\text{chance in \%}", xticks=(-20, -10, 0, 10, 20), yticks=(0, 0.04, 0.08), yticklabels=("0", "4", "8"))
    bars(a, [COINS100[50 + d] for d in range(-20, 21)], tint(LIGHT, 0.4), first=-20)
    a.path([(x / 5, bell(x / 5, 5)) for x in range(-105, 106)], color=HEAVY, width=1.6)
    b.caption = "their logarithms"
    pl.plot_frame(b, -21, 21, -9, 0.6, x="j", y=r"\ln(P/P_0)", xticks=(-20, -10, 0, 10, 20), yticks=(-8, -6, -4, -2, 0))
    b.path([(x / 5, -(x / 5) ** 2 / 50) for x in range(-105, 106)], color=HEAVY, width=1.6)
    for d in range(-20, 21, 2):
        y = math.log(COINS100[50 + d] / COINS100[50])
        assert abs(y + d * d / 50) < 0.15
        b.point((d, y), color=LIGHT)
