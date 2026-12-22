"""P2, Chapter 10, fig:sto-exr-flake. For a problem: how the mass of a flake and of a ball falls when each face loses the same."""

from _p2_10 import MARK, STONE, STONE_LINE

from chb.figlib import FULL, figure
from chb.figlib import physics as pl

assert round(1 - 0.5 ** (1 / 3), 3) == 0.206


@figure("p2-10-problem-flake-and-ball", size=(FULL, 2.8), kind="graph",
        alt="Left, a thin flake and a ball of stone with small arrows that point inward. Right, the share of the mass that is left "
            "against the time, from 1 to 0. Line P is straight. Line Q falls fast at first and then ever more slowly. Both "
            "reach zero at the time T.")
def flake(c):
    c.path([(0.4, 5.2), (5.4, 5.2), (5.4, 5.7), (0.4, 5.7)], closed=True, color=STONE_LINE, width=0.9, fill=STONE)
    for x in (1.6, 2.9, 4.2):
        c.arrow((x, 6.8), (x, 5.8), width=1.2)
        c.arrow((x, 4.1), (x, 5.1), width=1.2)
    c.text((2.9, 3.4), "a flake")
    c.circle((2.9, 1.3), 0.75, color=STONE_LINE, width=0.9, fill=STONE)
    for dx, dy in ((1, 0), (-1, 0), (0.71, 0.71), (-0.71, 0.71), (0.71, -0.71), (-0.71, -0.71)):
        c.arrow((2.9 + 1.75 * dx, 1.3 + 1.75 * dy), (2.9 + 0.88 * dx, 1.3 + 0.88 * dy), width=1.2)
    c.text((2.9, -0.9), "a ball")
    f = pl.Frame(c, (0, 1), (0, 1), box=(10.5, 0, 24.5, 6.8))
    f.axes("\\text{time}", "\\text{mass that is left}", xticks=[0, 0.5, 1], yticks=[0, 0.25, 0.5, 0.75, 1], xticklabels=["0", "T/2", "T"],
           yticklabels=["0", "", "1/2", "", "1"])
    c.segment(f(0, 1), f(1, 0), color="ink", width=1.8)
    c.path([f(t / 60, (1 - t / 60) ** 3) for t in range(61)], color=MARK, width=1.8)
    c.text(f(0.56, 0.52), "P", pos="right", gap=0)
    c.text(f(0.3, 0.42), "Q", pos="right", gap=0, color=MARK)
