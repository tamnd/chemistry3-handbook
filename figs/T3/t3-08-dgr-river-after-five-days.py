"""T3, Chapter 8, fig:dgr-dgr-river-after-five-days. The share that is left on the way down the river, for four half-lives."""

from _t3 import GONE, RIGHT, ROUND, WRONG, page, says, words
from _t3_03 import Paper
from _t3_08 import left

from chb.figlib import FULL, figure


@figure("t3-08-dgr-river-after-five-days", size=(FULL, 3.4), kind="graph",
        alt="Four curves over the five days of the trip. For a half-life of 1 day 3 percent are left at the sea, for 5 days 50 "
            "percent, for 28 days 88 percent and for 180 days 98 percent.")
def views(c):
    page(c, FULL, 3.4)
    f = Paper(c, (1.5, 9.6), (1.65, 7.6), (0, 5), (0, 100))
    f.bottom([0, 1, 2, 3, 4, 5], "days on the way, at 20 °C")
    f.left([0, 25, 50, 75, 100], "percent left", grid=True)
    for half, ink, dash, dy in ((180, WRONG, "solid", 0.08), (28, GONE, "dashed", -0.05), (5, ROUND, "solid", 0), (1, RIGHT, "dashed", 0)):
        c.path([f.at(0.05 * i, 100 * left(0.05 * i, half)) for i in range(101)], color=ink, width=2, dash=dash)
        v = 100 * left(5, half)
        words(c, 9.8, f.at(0, v)[1] + dy, f"{half} day{'s' if half > 1 else ''}: {v:.0f} percent", pos="right", colour=ink)
    words(c, 9.8, 8.2, "half-life: left at the sea", pos="right", colour="mutedtext")
    says(c, 13.2, 0.45, "computed from one half-life each")
