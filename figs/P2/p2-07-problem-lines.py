"""P2, Chapter 7, fig:cat-problem-lines. Two made-up lines of Arrhenius that cross at 1045 K."""

import math

from _p2_07 import MARK, PEROXIDE, R

from chb.figlib import WIDE, figure
from chb.figlib import physics as pl

PATHS = ((60, 1e6, MARK, "solid"), (200, 1e13, PEROXIDE, "dashed"))      # kJ/mol, 1/s


def lg(ea, a, x):
    """log10 of k at 1000 K / T = x."""
    return math.log10(a) - ea * x / (math.log(10) * R * 1000)


CROSS = 7 / (140 / (math.log(10) * R * 1000))
assert round(1000 / CROSS) == 1045 and round(lg(60, 1e6, 2) - lg(200, 1e13, 2), 1) == 7.6


@figure("p2-07-problem-lines", size=(WIDE, 2.9), aspect="auto", kind="graph",
        alt="A graph of the logarithm of the rate constant against 1000 kelvin divided by the temperature, from 0.8 to 2.0. A solid "
            "line falls from 3.5 to minus 0.3. A dashed line falls from 4.6 to minus 7.9. They cross at 0.96.")
def problem_lines(c):
    pl.plot_frame(c, 0.8, 2.0, -8.5, 5.5, x=r"1000\,\mathrm{K}/T", y="", xticks=(0.8, 1.0, 1.2, 1.4, 1.6, 1.8, 2.0),
                  yticks=(-8, -6, -4, -2, 0, 2, 4), grid=True)
    for ea, a, colour, dash in PATHS:
        c.curve([(x, lg(ea, a, x)) for x in (0.8, 2.0)], color=colour, width=1.6, dash=dash)
    c.text((1.6, lg(60, 1e6, 1.6)), "line 1", pos="above right", color=MARK, gap=4)
    c.text((1.6, lg(200, 1e13, 1.6)), "line 2", pos="below left", color=PEROXIDE, gap=4)
    c.label((0.8, 5.5), r"\log k", pos="above right", gap=5)
