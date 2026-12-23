"""P3, Chapter 12, fig:ext-two-potentials-meet. The prices of both sides of the water-gas reaction along the road."""

import math

from _p3_12 import GIBBS, LEFT, RIGHT, dot, formed, page, ph, rt, words

from chb.figlib import FULL, figure

COLOURS = "real"
T = 1000


def left(x):
    return formed("CO", T) + formed("H2O", T) + 2 * rt(T) * math.log((1 - x) / 2)


def right(x):
    return formed("CO2", T) + 2 * rt(T) * math.log(x / 2)


X = 0.5453
assert round(left(0.1), 1) == -406.1 and round(right(0.1), 1) == -445.7 and round(left(X), 1) == round(right(X), 1) == -417.5


@figure("p3-12-two-potentials-meet", size=(FULL, 3.2), kind="graph",
        alt="Two curves over the extent from 0 to 1 mol. The sum of the chemical potentials of carbon monoxide and water falls from "
            "minus 404 kJ/mol, slowly at first. That of carbon dioxide and hydrogen climbs steeply from the left and gets flatter. They cross at 0.545 "
            "mol and minus 417.5 kJ/mol. At 0.1 mol the gap is 39.6 kJ/mol.")
def meet(c):
    page(c, FULL, 3.2)
    f = ph.Frame(c, (0, 1), (-460, -400), box=(1.7, 0.95, 11.0, 7.3))
    f.axes("\\xi", "\\text{sum of }\\mu", "mol", "kJ/mol", xticks=(0, 0.2, 0.4, 0.6, 0.8, 1), yticks=(-460, -440, -420, -400))
    lo = 2 * math.exp((-460 - formed("CO2", T)) / (2 * rt(T)))
    f.curve(left, 0, 1 - 2 * math.exp((-460 + 392.865) / (2 * rt(T))), color=LEFT, width=1.8)
    f.curve(right, lo, 1, color=RIGHT, width=1.8)
    dot(c, f(X, left(X)))
    words(c, f(0.57, -408.5), "equal at 0.545 mol")
    c.text(f(0.23, -403.5), "$\\mathrm{CO} + \\mathrm{H_2O}$", color=LEFT)
    c.text(f(0.32, -432.5), "$\\mathrm{CO_2} + \\mathrm{H_2}$", color=RIGHT)
    c.arrow(f(0.1, left(0.1) - 0.5), f(0.1, right(0.1) + 0.7), color=GIBBS, width=1.2, both=True)
    c.text(f(0.105, -421), "$\\Delta G = -39.6$", pos="right", color=GIBBS, gap=2)
    c.arrow(f(0.9, left(0.9) + 0.7), f(0.9, right(0.9) - 0.5), color=GIBBS, width=1.2, both=True)
    c.text(f(0.905, -424), "$\\Delta G = +33.5$", pos="right", color=GIBBS, gap=2)
