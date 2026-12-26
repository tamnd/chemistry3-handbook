"""T1, Chapter 12, Section 4. What one more pan saves in a year against the hours of work, with what it costs in a year."""

from _t1 import page
from _t1_12 import BILL, GAS, GREY, PLANT, dot, plot, share, thousands, words

from chb.figlib import FULL, figure

H, TOP = 3.3, 20000
COST = 60000 * share(0.10, 10)
PANS = [("second", 823 - 416, GAS), ("third", 416 - 280, PLANT), ("fourth", 280 - 210, BILL)]        # kg of steam saved in an hour
STARTS = [COST / (0.030 * kg) for _, kg, _ in PANS]
assert round(COST, -1) == 9760 and [round(h, -1) for h in STARTS] == [800, 2390, 4650]


@figure("t1-12-second-pan-pays", size=(FULL, H), kind="graph",
        alt="A graph. Across go the hours of work in a year from 0 to 8000, up go dollars in a year from 0 to 20,000. A level grey line at 9760 dollars is the cost of one more pan. Three lines rise from zero: the second pan steeply, crossing the grey line at 800 hours, the third pan at 2390 hours and the fourth pan at 4650 hours.")
def way(c):
    page(c, FULL, H)
    at = plot(c, (1.75, 1.2, 12.3, 7.0), (0, 8000), (0, TOP), range(0, 8001, 1000), range(0, TOP + 1, 5000), xlabel="hours of work in a year",
              ylabel="dollars in a year", grid=True, tick=thousands, ytick=thousands)
    c.segment(at(0, COST), at(8000, COST), color=GREY, width=2.0)
    words(c, *at(6900, 8700), "cost of a pan, 9760", colour="mutedtext", halo=True)
    for (name, kg, colour), h, (u, v) in zip(PANS, STARTS, ((1100, 18600), (3600, 18600), (6900, 18000)), strict=True):
        each = 0.030 * kg
        end = min(8000, TOP / each)
        c.segment(at(0, 0), at(end, each * end), color=colour, width=1.8)
        p = at(h, COST)
        dot(c, p, colour, 0.11)
        words(c, p[0] + 0.12, p[1] - 0.36, thousands(round(h, -1)), pos="right", gap=1, colour=colour, halo=True)
        words(c, *at(u + (1200 if name == "second" else 0), v), f"{name} pan", colour=colour, halo=True)
