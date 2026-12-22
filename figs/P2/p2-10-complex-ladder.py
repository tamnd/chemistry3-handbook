"""P2, Chapter 10, fig:sto-shares. The three forms of silver against the free ammonia."""

from _p2_10 import MARK

from chb.figlib import FULL, figure
from chb.figlib import chem as ch
from chb.figlib import physics as pl

B1, B2 = 10 ** 3.33, 10 ** 7.24


def shares(n):
    t = 1 + B1 * n + B2 * n * n
    return 1 / t, B1 * n / t, B2 * n * n / t


assert 19 < 1 / shares(1e-3)[0] < 21 and round(1 / shares(0.1)[0], -4) == 170000


@figure("p2-10-complex-ladder", size=(FULL, 2.6), kind="graph",
        alt="The share of three forms of silver from 0 to 1 against free ammonia on a log axis from 0.000001 to 0.1 mole in a "
            "litre. The free ion falls from 1 to 0 between 0.00001 and 0.01. The form with one ammonia has a low hill of "
            "0.2. The form with two rises to 1.")
def ladder(c):
    f = pl.Frame(c, (-6, -1), (0, 1), box=(0, 0, 18, 6.4))
    f.axes("\\text{free ammonia}", "\\text{share}", xunit="\\text{mol/L}", xticks=[-6, -5, -4, -3, -2, -1], yticks=[0, 0.5, 1],
           xticklabels=[f"10^{{{k}}}" for k in range(-6, 0)])
    for k, (name, spot, colour) in enumerate((("Ag+", (-4.75, 0.78), "ink"), ("AgNH3+", (-2.7, 0.24), "#B3372B"),
                                              ("Ag(NH3)2+", (-2.35, 0.8), MARK))):
        c.path([f(-6 + j / 40, shares(10 ** (-6 + j / 40))[k]) for j in range(201)], color=colour, width=1.9)
        c.label(f(*spot), ch.tex(name), pos="center", color=colour)
