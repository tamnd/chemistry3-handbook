"""P2, Chapter 10, fig:sto-exr-two-salts. For a problem: two halides in one glass, without their names."""

from _p2_10 import LOGK, MARK

from chb.figlib import FULL, figure
from chb.figlib import physics as pl

START = -2.0
FIRST, SECOND = LOGK["AgBr"] - START, LOGK["AgCl"] - START
LEFT = LOGK["AgBr"] - SECOND
assert abs(10 ** (LEFT - START) - 0.0030) < 5e-5


@figure("p2-10-problem-two-salts", size=(FULL, 2.8), kind="graph",
        alt="Log axes. Free silver from 10 to the minus 12 to 10 to the minus 5, two ions from 10 to the minus 6 to 10 to the "
            "minus 1. Both lines start flat at 0.01. Line 1 begins to fall at 10 to the minus 10.3, line 2 at 10 to the "
            "minus 7.75. There line 1 is at 3 times 10 to the minus 5.")
def two_salts(c):
    f = pl.Frame(c, (-12, -5), (-6, -1), box=(0, 0, 18, 6.8))
    f.axes("\\text{free silver}", "\\text{in the water}", xunit="\\text{mol/L}", yunit="\\text{mol/L}", xticks=list(range(-12, -4)),
           yticks=[-6, -5, -4, -3, -2], xticklabels=[f"10^{{{k}}}" for k in range(-12, -4)],
           yticklabels=[f"10^{{{k}}}" for k in range(-6, -1)])
    c.segment(f(SECOND, -6), f(SECOND, START), color="muted", width=0.8, dash="dashed")
    c.path([f(-12, START), f(SECOND, START), f(-5, LOGK["AgCl"] + 5)], color="ink", width=2.0)
    c.path([f(-12, START - 0.09), f(FIRST, START - 0.09), f(LOGK["AgBr"] + 6, -6)], color=MARK, width=2.0)
    c.text(f(-8.9, -3.0), "1", pos="right", gap=0, color=MARK)
    c.text(f(-6.7, -2.7), "2", pos="right", gap=0)
