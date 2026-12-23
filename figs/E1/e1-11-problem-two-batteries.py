"""E1, Chapter 11, fig:led-problem-two-batteries. Two measured cells of data/E1/cell-ageing (zhu2022): P is 25-8, Q is 35-2."""

import os

from _e1 import page
from _e1_11 import capacities, frame, thousands, words

from chb.figlib import FULL, figure

HERE = os.path.dirname(os.path.abspath(__file__))
CELLS = capacities(os.path.join(HERE, "../../data/E1/cell-ageing/extract/capacity.csv"))
P, Q = CELLS["25-8"], CELLS["35-2"]
assert round(dict(P)[300], 1) == 84.6 and round(dict(Q)[300], 1) == 90.2


@figure("e1-11-problem-two-batteries", size=(FULL, 2.8), kind="graph",
        alt="Two falling curves in percent of the first charge against the number of charges. P bends down and crosses 80 percent before 350 charges. Q goes down "
            "almost straight and crosses 80 percent after 1000 charges.")
def two(c):
    page(c, FULL, 2.8)
    at = frame(c, 1.5, 1.45, 11.4, 4.6, tuple(range(0, 1301, 100)), (75, 80, 85, 90, 95, 100), "number of full charges", "percent of the first charge",
               form=thousands)
    for x in range(100, 1301, 100):
        c.segment(at(x, 75), at(x, 100), color="muted", width=0.3)
    for q, name, colour, where in ((P, "P", "#1D4ED8", (245, 86.4)), (Q, "Q", "#B45309", (700, 86.4))):
        c.path([at(*p) for p in q], color=colour, width=2.0)
        c.circle(at(*q[-1]), 0.09, fill=colour, color="white", width=0.5)
        words(c, *at(*where), name, color=colour, size="large")
