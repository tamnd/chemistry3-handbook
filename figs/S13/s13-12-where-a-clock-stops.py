"""S13, Chapter 12, fig:dec-where-a-clock-stops. How old a bone looks when one part in a hundred of its carbon is new."""

import math

from _s13 import page
from _s13_12 import ALPHA, HALF, YEAR

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

T = HALF["C-14"] / YEAR / 1000


def looks(t, new=0.01):
    return -T * math.log2((1 - new) * 0.5 ** (t / T) + new)


assert abs(looks(50) - 36.2) < 0.05 and abs(T * math.log2(100) - 37.9) < 0.05 and abs(looks(10) - 9.8) < 0.1


@figure("s13-12-where-a-clock-stops", size=(FULL, 2.75), kind="graph",
        alt="The age that the clock shows against the true age, both in thousands of years. A dashed straight line shows a clean "
            "bone. The curve for a bone with one percent of new carbon follows it up to about 20 thousand years, then it bends and "
            "becomes level at 38 thousand years. A bone of 50 thousand years looks 36 thousand years old.")
def curve(c):
    page(c, FULL, 2.75)
    f = ph.Frame(c, (0, 80), (0, 62), box=(1.3, 1.3, 12.6, 5.9))
    f.axes("", r"\text{Age that the clock shows (thousands of years)}", "", "", xticks=range(0, 81, 10), yticks=(0, 10, 20, 30, 40, 50, 60))
    c.text((6.95, 0.45), "True age (thousands of years)")
    c.segment(f(0, 0), f(60, 60), color="ink", width=0.9, dash="dashed")
    c.curve(f.fn(looks), color=ALPHA)
    c.text(f(47, 55), "a clean bone", pos="left")
    c.text(f(66, 32), "1 part of 100 is new carbon", color=ALPHA)
    c.helper(f(50, 0), f(50, looks(50)))
    c.helper(f(0, looks(50)), f(50, looks(50)))
    c.point(f(50, looks(50)), color=ALPHA, r=2.4)
