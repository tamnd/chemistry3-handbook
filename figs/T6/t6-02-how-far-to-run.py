"""T6, Chapter 2, fig:rfd-how-far-to-run. The share of 20,000 simulated tables with eight readings that the wrong first-order law fits better (numpy default_rng(1), truth second order, error 0.01). The simulation is too long for a figure, so its results stand here as numbers."""

from _t6 import GREY, mark, page, plot, says, words
from _t6_02 import TWO, law

from chb.figlib import FULL, figure


@figure("t6-02-how-far-to-run", size=(FULL, 3.3), kind="graph",
        alt="A graph of the share of tables with the wrong winner against the conversion at which the run stops. It falls from 46 "
            "in 100 at 10 percent to 18 at 30 percent, 4 at 40 percent and near zero from 50 percent on. A dashed line marks a coin "
            "at 50.")
def views(c):
    page(c, FULL, 3.3)
    at = plot(c, (1.5, 1.75, 12.6, 6.8), (0, 80), (0, 55), (0, 10, 20, 30, 40, 50, 60, 70, 80), (0, 10, 20, 30, 40, 50), "A that has reacted when the run stops, percent", "tables of 100 where the wrong law wins")
    got = [(10, 46.2), (20, 34.4), (30, 17.6), (40, 3.5), (50, 0.2), (60, 0), (70, 0), (80, 0)]
    c.segment(at(0, 50), at(80, 50), color=GREY, dash="dashed", width=1.0)
    words(c, *at(80, 52.3), "a coin", pos="left", colour="mutedtext")
    c.path([at(*p) for p in got], color=TWO, width=1.6)
    for p in got:
        mark(c, *at(*p), colour=TWO)
    x = at(100 - 100 * law(2, 0.02)(24), 0)[0]
    c.segment((x, 1.75), (x, at(0, 13.2)[1]), color=GREY, width=1.0)
    c.segment((x + 0.05, at(0, 14)[1]), (x + 1.2, at(0, 29)[1]), color=GREY, width=0.8)
    words(c, x + 1.3, at(0, 30)[1], ["the opening table", "stops here"], pos="right")
    says(c, 13.2, 0.35, "simulated, 20,000 tables for each point")
