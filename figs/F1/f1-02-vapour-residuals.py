"""F1, Chapter 2, fig:lgs-vapour-residuals. What is left of the six points of the vapour pressure when the best line is taken away."""

import math

from _f1_02 import GREEN, INVERSE, RED, V_HEIGHT, V_REST, V_SLOPE, WARM, vapour

from chb.figlib import FULL, figure
from chb.figlib import physics as ph


def rest(x):
    return math.log(vapour(1000 / x)) - V_HEIGHT - V_SLOPE * x


@figure("f1-02-vapour-residuals", size=(FULL, 2.0), kind="graph",
        alt="Six points above and below a level line at zero, against 1000 kelvin divided by T. From left to right they are at minus 0.017, plus 0.006, "
            "plus 0.017, plus 0.012, minus 0.004 and minus 0.013. A dashed arch runs through them.")
def vapour_residuals(c):
    f = ph.Frame(c, (2.6, 3.5), (-0.03, 0.03), box=(0, 0, 17.0, 6.0))
    f.axes("", "", "", "", xticks=(2.6, 2.8, 3.0, 3.2, 3.4), yticks=(-0.02, 0, 0.02), yticklabels=("-0.02", "0", "0.02"), over=0.3)
    c.label((17.3, 0), r"1{,}000\,\mathrm{K}/T", pos="right", gap=3)
    c.text((0.4, 6.5), "what is left of ln p", pos="right", gap=0)
    c.segment(f(2.6, 0), f(3.5, 0), color=GREEN, width=1.4)
    c.curve(f.fn(rest, 2.66, 3.43, n=120), color=RED, width=0.9, dash="dashed")
    for t, x, d in zip(WARM, INVERSE, V_REST, strict=True):
        assert abs(rest(x) - d) < 5e-4
        c.segment(f(x, 0), f(x, d), color="muted", width=0.8)
        c.text(f(x, d), f"{t} °C", pos="above" if d > 0 else "below left" if t == 25 else "below", gap=5)
    c.points(f.pts(INVERSE, V_REST), color="ink", r=3)
