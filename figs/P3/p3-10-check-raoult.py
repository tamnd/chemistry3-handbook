"""P3, Chapter 10, fig:mix-check-raoult. Two ideal liquids P and Q for the questions."""

from _p3 import page
from _p3_10 import FIRST, SECOND, pl

from chb.figlib import WIDE, figure

H = 2.3


@figure("p3-10-check-raoult", size=(WIDE, H), kind="graph",
        alt="Pressure in kilopascals against the mole fraction of P. Three straight lines: the part of P from 0 to 80, the part of "
            "Q from 40 to 0, and the total from 40 to 80.")
def check_raoult(c):
    page(c, WIDE, H)
    f = pl.Frame(c, (0, 1), (0, 80), box=(1.2, 0.9, 8.6, 5.1))
    f.axes(r"x_{\mathrm{P}}", "p", "", "kPa", xticks=(0, 0.25, 0.5, 0.75, 1), yticks=(0, 20, 40, 60, 80))
    f.curve(lambda x: 80 * x, color=FIRST)
    f.curve(lambda x: 40 * (1 - x), color=SECOND, dash="dashed")
    f.curve(lambda x: 40 + 40 * x, color="ink")
    c.text(f(0.3, 24) + (0.1, -0.05), "P", pos="below right", color=FIRST)
    c.text(f(0.8, 8) + (0.05, 0.1), "Q", pos="above right", color=SECOND)
    c.text(f(0.42, 57) + (-0.05, 0.12), "total", pos="above left")
