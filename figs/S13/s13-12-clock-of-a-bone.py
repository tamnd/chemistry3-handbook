"""S13, Chapter 12, fig:dec-clock-of-a-bone. The share of carbon-14 that is left, with three finds."""

import math

from _s13 import page
from _s13_12 import ALPHA, HALF, LIVE, YEAR

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

T = HALF["C-14"] / YEAR / 1000          # thousands of years
FINDS = (0.78, "a cloth"), (0.45, "grains of wheat"), (0.25, "a bone")


def age(share):
    return -T * math.log2(share)


assert abs(T - 5.7) < 1e-9 and [round(age(s), 2) for s, _ in FINDS] == [2.04, 6.57, 11.4]


@figure("s13-12-clock-of-a-bone", size=(FULL, 2.75), kind="graph",
        alt="A falling curve: the share of carbon-14 that is left against the time since death, from 0 to 30 thousand years. Three "
            "finds are marked on it: a cloth with 0.78 at 2040 years, grains of wheat with 0.45 at 6570 years, and a bone with 0.25 "
            "at 11,400 years.")
def curve(c):
    page(c, FULL, 2.75)
    f = ph.Frame(c, (0, 30), (0, 1.1), box=(1.3, 1.3, 12.6, 5.9))
    f.axes("", r"\text{Share of carbon-14 left}", "", "", xticks=range(0, 31, 5), yticks=(0, 0.25, 0.5, 0.75, 1))
    c.curve(f.fn(lambda t: 0.5 ** (t / T)), color=LIVE)
    c.text((6.95, 0.45), "Time since death (thousands of years)")
    for s, words in FINDS:
        t = age(s)
        c.segment(f(0, s), f(t, s), color=ALPHA, width=0.9, dash="dashed")
        c.arrow(f(t, s), f(t, 0), color=ALPHA, width=0.9)
        c.point(f(t, s), color=ALPHA, r=2.4)
        c.text(f(t + 0.5, s + 0.045), f"{words}, {100 * t:.0f}0 years" if t < 10 else f"{words}, 11,400 years", pos="right", color=ALPHA)
