"""P3, Chapter 10, fig:mix-check-henry. Two gases R and S in water, for the questions."""

from _p3 import page
from _p3_10 import FIRST, SECOND, pl

from chb.figlib import WIDE, figure

H = 2.2


@figure("p3-10-check-henry", size=(WIDE, H), kind="graph",
        alt="Amount of dissolved gas in 1 kilogram of water against the pressure of the gas. Two straight lines from zero. The line "
            "of R is steep and the line of S is flat. No numbers stand on the axes.")
def check_henry(c):
    page(c, WIDE, H)
    f = pl.Frame(c, (0, 4), (0, 4), box=(1.0, 0.8, 7.8, 4.8))
    f.axes("p", "", xticks=(1, 2, 3, 4), yticks=(1, 2, 3, 4), xticklabels=[""] * 4, yticklabels=[""] * 4)
    c.text(f(0, 4) + (0.15, 0.35), "amount in 1 kg of water", pos="right")
    f.curve(lambda x: 1.15 * x, 0, 3.35, color=FIRST)
    f.curve(lambda x: 0.35 * x, 0, 4, color=SECOND, dash="dashed")
    c.text(f(2.6, 2.99) + (-0.08, 0.1), "R", pos="above left", color=FIRST)
    c.text(f(3.2, 1.12) + (0, 0.12), "S", pos="above left", color=SECOND)
