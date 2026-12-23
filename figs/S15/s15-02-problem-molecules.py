"""S15, Chapter 2, fig:doz-problem-molecules. Six molecules of ammonia in a box."""

from _s15 import page

from chb.figlib import chem as ch
from chb.figlib import figure

SIZE = (4.3, 1.7)
PLACES = ((1.4, 3.05), (4.3, 3.0), (7.5, 3.15), (2.5, 1.25), (5.6, 1.2), (9.1, 1.4))


@figure("s15-02-problem-molecules", size=SIZE, kind="particles",
        alt="A box with six molecules of ammonia. Each has one blue ball of nitrogen and three white balls of hydrogen.")
def six(c):
    page(c, *SIZE)
    ch.box(c, 0.1, 0.15, 10.8, 4.15)
    for k, p in enumerate(PLACES):
        ch.molecule(c, p, "NH3", r=0.42, turn=50 * k)
