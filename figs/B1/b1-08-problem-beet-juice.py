"""B1, Chapter 8, fig:mmk-problem-beet. The curve of the enzyme of 1913 and two rates of an invented juice."""

from _b1 import PROTEIN, page
from _b1_03 import graph
from _b1_08 import law, line, plain, say
from chb.figlib import FULL, figure

KM, RMAX = 16.4, 0.764


@figure("b1-08-problem-beet-juice", size=(FULL, 2.8), kind="graph",
        alt="The rate against the sucrose from 0 to 160 millimoles per litre, a curve that bends towards 0.76. Two level lines at 0.29 and at 0.66 lead from the axis to the curve.")
def draw(c):
    page(c, FULL, 2.8)
    at = graph(c, 1.3, 1.35, 11.4, 4.9, (0, 160), (0, 0.8), range(0, 161, 20), (0, 0.2, 0.4, 0.6, 0.8), "sucrose in mmol/L", "rate in mmol/(L min)", fx=plain, fy=plain)
    line(c, at, lambda s: law(s, KM, RMAX), 0, 160, PROTEIN, 2.2, power=2)
    for r, s in ((0.29, 10.0), (0.66, 104.0)):
        assert abs(KM * r / (RMAX - r) - s) < 0.5
        c.arrow(at(0, r), at(KM * r / (RMAX - r), r), width=1.2)
    say(c, at(14, 0.27), "0.29", gap=2)
    say(c, at(60, 0.66), "0.66", "above", gap=3)
