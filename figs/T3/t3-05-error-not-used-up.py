"""T3, Chapter 5, fig:cbr-wrong-not-used-up. The filling of a vessel stays the same, while the metal that was bought grows."""

from _t3 import GONE, ROUND, page, says
from _t3_05 import Paper, beside

from chb.figlib import figure


@figure("t3-05-error-not-used-up", size=(5.3, 2.8), kind="graph", aspect="auto",
     alt="Batches from 0 to 200 to the right, metal in fillings from 0 to 5 up. A flat violet line at 1 is the working metal in the vessel. An ochre line rises evenly from 1 to 5: all that was bought when 2 percent are added after each batch.")
def notup(c):
    page(c, 5.3, 2.8)
    p = Paper(c, (1.4, 12.4), (1.4, 5.9), (0, 200), (0, 5))
    p.left(range(0, 6), "fillings of the vessel", grid=True)
    p.bottom(range(0, 201, 50), "batches", grid=True)
    c.segment(p.at(0, 1), p.at(200, 1), color=ROUND, width=2.2)
    c.segment(p.at(0, 1), p.at(200, 5), color=GONE, width=2.2)
    beside(c, p.at(105, 0.6), "at work in the vessel", "right", 0.0, color=ROUND)
    beside(c, p.at(100, 3.75), "bought by then", "left", 0.0, color=GONE)
    beside(c, p.at(200, 5), "5", "right", 0.15, color=GONE)
    beside(c, p.at(200, 1), "1", "right", 0.15, color=ROUND)
    says(c, 13.2, 6.6, "computed for 2 percent in each batch")
