"""B1, Chapter 8, fig:mmk-check-read. An invented curve from which both numbers can be read."""

from _b1 import PROTEIN, page
from _b1_03 import graph
from _b1_08 import law, line
from chb.figlib import FULL, figure

KM, RMAX = 2.0, 8.0                                       # mmol/L, µmol/(L min); invented


@figure("b1-08-check-read-multiple", size=(FULL, 2.7), kind="graph",
        alt="A curve of the rate in micromoles per litre and minute against the substrate in millimoles per litre. It passes 4 at 2 and comes near a dashed line at 8.")
def draw(c):
    page(c, FULL, 2.7)
    at = graph(c, 1.3, 1.35, 11.5, 4.65, (0, 20), (0, 9), range(0, 21, 2), range(0, 10, 2), "substrate in mmol/L", r"rate in µmol/(L min)")
    assert law(2, KM, RMAX) == 4 and law(6, KM, RMAX) == 6
    c.segment(at(0, 8), at(20, 8), width=1.0, dash="dashed")
    line(c, at, lambda s: law(s, KM, RMAX), 0, 20, PROTEIN, 2.2, power=1.6)
