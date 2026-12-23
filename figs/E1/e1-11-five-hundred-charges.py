"""E1, Chapter 11, fig:led-five-hundred-charges. All 55 cells of data/E1/cell-ageing (zhu2022), in percent of the first charge."""

import os

from _e1 import page
from _e1_11 import capacities, frame, thousands, words

from chb.figlib import FULL, figure, tint

HERE = os.path.dirname(os.path.abspath(__file__))
CELLS = capacities(os.path.join(HERE, "../../data/E1/cell-ageing/extract/capacity.csv"))
GROUPS = (("45", "#B91C1C", "45-25"), ("35", "#B45309", "35-2"), ("25", "#1D4ED8", "25-5"))
assert len(CELLS) == 55 and round(dict(CELLS["25-5"])[300]) == 89


@figure("e1-11-five-hundred-charges", size=(FULL, 3.0), kind="graph",
        alt="Lines for 55 cells. Upward: percent of the first charge, from 70 to 100. To the right: number of full charges, from 0 to 1400. All lines fall fast at "
            "first and then slowly. The cells at 25 degrees bend down after 300 charges and end before 500. Those at 45 degrees end at about 900, and those at 35 "
            "degrees between 1100 and 1300. One line of each group is thick.")
def charges(c):
    page(c, FULL, 3.0)
    at = frame(c, 1.5, 1.45, 11.4, 5.1, tuple(range(0, 1401, 200)), (70, 75, 80, 85, 90, 95, 100), "number of full charges", "percent of the first charge",
               form=thousands)
    for t, colour, _ in GROUPS:
        for name, q in CELLS.items():
            if name.startswith(t):
                c.path([at(*p) for p in q], color=tint(colour, 0.55), width=0.5)
    for _, colour, name in GROUPS:
        q = CELLS[name]
        c.path([at(*p) for p in q], color=colour, width=2.2)
        c.circle(at(*q[-1]), 0.09, fill=colour, color="white", width=0.5)
    words(c, *at(455, 75.8), "25 °C", color="#1D4ED8")
    words(c, *at(930, 72.8), "45 °C", color="#B91C1C")
    words(c, *at(1285, 78.6), "35 °C", color="#B45309")
