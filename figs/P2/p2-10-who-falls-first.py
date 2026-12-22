"""P2, Chapter 10, fig:sto-who-falls-first. Chloride and iodide in one glass while the free silver grows."""

import math

from _p2_10 import LOGK, MARK

from chb.figlib import FULL, figure
from chb.figlib import physics as pl

START = -2.0
FIRST, SECOND = LOGK["AgI"] - START, LOGK["AgCl"] - START
LEFT = LOGK["AgI"] - SECOND
assert abs(FIRST + 14.07) < 1e-9 and abs(SECOND + 7.75) < 1e-9 and abs(10 ** LEFT - 4.8e-9) < 1e-10
assert 2.0e6 < 10 ** (SECOND - FIRST) < 2.2e6


@figure("p2-10-who-falls-first", size=(FULL, 2.8), kind="graph",
        alt="Log axes. Free silver from 10 to the minus 16 to 10 to the minus 6, the two halides from 10 to the minus 10 to "
            "10 to the minus 1. Both start flat at 0.01. The iodide begins to fall at 10 to the minus 14. The chloride "
            "stays flat until 10 to the minus 7.75. There the iodide is down at 5 times 10 to the minus 9.")
def who_first(c):
    f = pl.Frame(c, (-16, -6), (-10, -1), box=(0, 0, 18, 6.8))
    f.axes("\\text{free silver}", "\\text{in the water}", xunit="\\text{mol/L}", yunit="\\text{mol/L}", xticks=list(range(-16, -5, 2)),
           yticks=[-10, -8, -6, -4, -2], xticklabels=[f"10^{{{k}}}" for k in range(-16, -5, 2)],
           yticklabels=[f"10^{{{k}}}" for k in (-10, -8, -6, -4, -2)])
    c.segment(f(SECOND, -10), f(SECOND, START), color="muted", width=0.8, dash="dashed")
    c.path([f(-16, START), f(SECOND, START), f(-6, LOGK["AgCl"] + 6)], color="ink", width=2.0)
    c.path([f(-16, START - 0.12), f(FIRST, START - 0.12), f(LOGK["AgI"] + 10, -10)], color=MARK, width=2.0)
    c.circle(f(SECOND, LEFT), 0.17, color=None, fill=MARK)
    c.text(f(-10.6, -1.45), "chloride", pos="right", gap=0)
    c.text(f(-11.6, -4.0), "iodide", pos="right", gap=0, color=MARK)
    c.text(f(-13.9, -7.6), "silver iodide falls", pos="right", gap=0, color=MARK)
    c.text(f(-7.5, -5.8), "both fall", pos="right", gap=0)
    c.text(f(SECOND - 0.25, LEFT - 0.35), "iodide that is left", pos="left", gap=0, color=MARK)
    assert math.isclose(LEFT, -8.32, abs_tol=0.005)
