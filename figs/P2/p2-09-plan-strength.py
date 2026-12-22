"""P2, Chapter 9, fig:buf-plan-strength. How far 2.0 mmol of strong acid moves 250 mL of a buffer with equal parts, against its strength."""

import math

from _p2_09 import ACID

from chb.figlib import FULL, figure
from chb.figlib import physics as pl


def fall(c):
    """The fall of the pH, from the ratio: c is both partners together in mol/L."""
    half = 250 * c / 2
    return math.log10((half + 2.0) / (half - 2.0))


assert round(fall(0.14), 2) == 0.10 and round(fall(0.14), 3) == 0.100
assert [round(fall(c), 2) for c in (0.05, 0.10, 0.20)] == [0.29, 0.14, 0.07]
START = 0.03


@figure("p2-09-plan-strength", size=(FULL, 2.4), kind="graph",
        alt="The fall of the pH against the strength of the buffer from 0 to 0.3 mol/L. The curve comes down steeply and then flattens. At 0.05 mol/L "
            "the pH falls by 0.29, at 0.14 mol/L by 0.10, and at 0.20 mol/L by 0.07. A dashed line marks the allowed 0.10.")
def plan_strength(c):
    f = pl.Frame(c, (0, 0.30), (0, 0.6), box=(0, 0, 13.0, 6.6))
    f.axes(r"c", r"\text{fall of the pH}", r"mol/L", "", xticks=(0, 0.05, 0.10, 0.15, 0.20, 0.25, 0.30),
           xticklabels=["0", "0.05", "0.10", "0.15", "0.20", "0.25", "0.30"], yticks=(0, 0.1, 0.2, 0.3, 0.4, 0.5),
           yticklabels=["0", "0.1", "0.2", "0.3", "0.4", "0.5"], over=0.25)
    c.curve([f(START + (0.30 - START) * i / 300, fall(START + (0.30 - START) * i / 300)) for i in range(301)], color="accent", width=1.8)
    c.segment(f(0, 0.10), f(0.30, 0.10), color=ACID, width=1.0, dash="dashed")
    c.text(f(0.255, 0.10), "you may lose 0.10", pos="above", gap=5, color=ACID)
    c.segment(f(0.14, 0), f(0.14, fall(0.14)), width=0.9, dash="dashed")
    c.points([f(x, fall(x)) for x in (0.05, 0.14, 0.20)], color="ink", r=3.0)
    c.text(f(0.05, fall(0.05)), "0.05 mol/L falls by 0.29", pos="right", gap=8)
    c.text(f(0.14, fall(0.14)), "0.14 mol/L", pos="above right", gap=9)
    c.text(f(0.20, fall(0.20)), "0.07", pos="below right", gap=5)
    c.view(-1.2, 17.0, -1.2, 7.4)
