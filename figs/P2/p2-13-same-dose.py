"""P2, Chapter 13, fig:sea-same-dose. The same carbon dioxide stirred into pure water and into sea water."""

import math

from _p2_13 import GAS, LAST, MARK, constants, find_ph

from chb.figlib import FULL, figure
from chb.figlib import physics as pl

K, C0, A = constants(*LAST[:2]), LAST[2] * 1e-6, LAST[3] * 1e-6
KA, KW = 10 ** -6.37, 1e-14                            # pure water at 25 degrees, as in Chapter 8


def pure(x):
    """The pH of pure water with x µmol of CO2 in a kilogram: h^2 = KA (C - h) + KW, by halving."""
    lo, hi = 3.0, 7.0
    for _ in range(50):
        p = (lo + hi) / 2
        h = 10 ** -p
        minus = KW / h + x * 1e-6 * KA / (KA + h)
        lo, hi = (p, hi) if h > minus else (lo, p)
    return lo


def sea(x):
    return find_ph(A, C0 + x * 1e-6, K)


assert [round(v, 2) for v in (pure(1), pure(10), pure(50), sea(0), sea(10), sea(50))] == [6.31, 5.73, 5.36, 8.04, 8.02, 7.95]


@figure("p2-13-same-dose", size=(FULL, 2.4), kind="graph", aspect="auto",
        alt="The pH against the carbon dioxide added to one kilogram of water, from 0 to 50 micromoles. The curve of pure water "
            "falls at once from 7 to 5.7 at 10 micromoles and ends at 5.36. The line of sea water goes from 8.04 "
            "to 7.95 and looks level.")
def same_dose(c):
    f = pl.Frame(c, (0, 50), (5, 8.5))
    f.axes("\\mathrm{CO_2}\\ \\text{added}", "\\mathrm{pH}", "µmol/kg", xticks=range(0, 51, 10),
           yticks=(5, 6, 7, 8))
    xs = [0.02 * k ** 2 for k in range(51)]
    f.curve((xs, [pure(x) for x in xs]), color=GAS)
    f.curve((xs, [sea(x) for x in xs]), color=MARK)
    c.text(f(30, 8.2), "sea water", color=MARK, pos="center")
    c.text(f(30, 5.75), "pure water", color=GAS, pos="center")
    c.point(f(10, pure(10)), color=GAS, r=2.4)
    c.label(f(10, pure(10)), "5.73", pos="above right", color=GAS, tick=True)
