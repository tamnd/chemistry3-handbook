"""P2, Chapter 8, fig:pro-very-dilute. The pH of a strong acid that is made more and more dilute, with the water and without it."""

import math

from _p2_08 import ACID, BASE, KW

from chb.figlib import FULL, figure
from chb.figlib import physics as pl


def exact(k):
    """The pH of a strong acid with 10^k mol/L."""
    conc = 10.0 ** k
    return -math.log10((conc + math.sqrt(conc * conc + 4 * KW)) / 2)


assert round(exact(-8), 2) == 6.98 and abs(exact(-6) - 6) < 0.005 and round(exact(-7), 2) == 6.79


@figure("p2-08-very-dilute", size=(FULL, 2.5), kind="graph",
        alt="The pH of a strong acid against its concentration, from 0.01 to ten to the minus 10 moles in a litre. The curve rises by one step "
            "of pH for each dilution by ten, until about ten to the minus 6. Then it bends and stays under 7. A dashed line without the "
            "water goes on to 8 and more, which is wrong.")
def very_dilute(c):
    f = pl.Frame(c, (2, 10), (2, 9), box=(0, 0, 13.6, 8.0))
    f.axes("c", r"\mathrm{pH}", r"\mathrm{mol/L}", "", xticks=(2, 4, 6, 8, 10), xticklabels=("10^{-2}", "10^{-4}", "10^{-6}", "10^{-8}", "10^{-10}"),
           yticks=range(2, 10), over=0.25)
    c.segment(f(2, 7), f(10, 7), color="muted", width=0.8)
    c.path([f(6, 6), f(8.8, 8.8)], color=BASE, width=1.2, dash="dashed")
    c.curve(f.fn(lambda x: exact(-x), 2, 10, n=200), color=ACID, width=1.9)
    c.points([f(8, 8)], color=BASE, r=3)
    c.points([f(8, exact(-8))], color=ACID, r=3)
    c.text(f(8.8, 8.8), "the acid by itself: wrong", pos="right", gap=4, color=BASE)
    c.text(f(10, 7), "neutral", pos="above right", gap=3)
    c.text(f(10, exact(-10)), "the acid and the water", pos="below right", gap=5, color=ACID)
