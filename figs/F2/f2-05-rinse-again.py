"""F2, Chapter 5, fig:mak-rinse-again. The salt that is still in the beaker after each rinse, on a scale of tens: law:mak-rinse with r = 0.5 mL."""

import math

from chb.figlib import WIDE, figure
from chb.figlib import physics as ph

REST = 0.5                                                      # mL that stay on the wall
FIRST = REST / 50                                               # the share of the salt in it before the first rinse
SIZES = ((5, "series1", "circle"), (10, "series2", "square"), (20, "series3", "ring"))


def left(k, v):
    """The share of all the salt, in percent, after k rinses with v mL."""
    return 100 * FIRST * (REST / (REST + v)) ** k


assert round(left(1, 10), 3) == 0.048 and round(left(2, 10), 4) == 0.0023


@figure("f2-05-rinse-again", size=(WIDE, 2.7), kind="graph",
        alt="Three straight lines go down from one percent before the first rinse, on a scale where each step is a factor of ten. After three rinses 0.0008 percent is left "
            "with 5 millilitres each time, 0.0001 percent with 10, and 0.00001 percent with 20. A dashed line at 0.08 percent is what a good flask of 100 millilitres may be wrong.")
def rinse_again(c):
    f = ph.Frame(c, (0, 3.2), (-5.4, 0.2), box=(0, 0, 8.0, 5.2))
    names = ("0.00001", "0.0001", "0.001", "0.01", "0.1", "1")
    f.axes("k", "", "", "", xticks=(0, 1, 2, 3), yticks=range(-5, 1), xticklabels=("0", "1", "2", "3"), yticklabels=names)
    c.text(f(0, 0.2) + (0.2, 0.42), "salt left in the beaker, \\%", pos="right")
    c.helper(f(0, math.log10(0.08)), f(3.2, math.log10(0.08)))
    c.text(f(3.25, math.log10(0.08)), "the flask itself", pos="right", color="muted")
    for (v, colour, mark), dash in zip(SIZES, ("solid", "dashed", "dotted"), strict=True):
        pts = [f(k, math.log10(left(k, v))) for k in range(4)]
        c.path(pts, color=colour, width=1.2, dash=dash)
        for p in pts[1:]:
            if mark == "square":
                c.polygon([(p[0] + a, p[1] + b) for a, b in ((-0.09, -0.09), (0.09, -0.09), (0.09, 0.09), (-0.09, 0.09))], fill=colour, color=colour, width=0.5)
            else:
                c.circle(p, 0.09, fill=colour if mark == "circle" else "white", color=colour, width=1.0)
        c.text(pts[-1] + (0.15, 0), f"{v} mL", pos="right", color=colour)
    c.point(f(0, 0), color="ink")
