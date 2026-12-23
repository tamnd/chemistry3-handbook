"""A1, Chapter 14, fig:qua-lie. A chart whose limits were computed from all twenty points, with the jump inside. The numbers are invented."""

from statistics import mean, stdev

from _a1_14 import Chart, LIMIT, page, words

from chb.figlib import FULL, figure

VALUES = (10.02, 9.97, 10.05, 9.96, 10.00, 10.04, 9.95, 10.01, 9.98, 10.06, 9.94, 10.02, 10.19, 10.23, 10.17, 10.25, 10.20, 10.16, 10.22, 10.18)
MID, S = mean(VALUES), stdev(VALUES)
assert (round(MID, 2), round(MID - 3 * S, 2), round(MID + 3 * S, 2)) == (10.08, 9.76, 10.4)


@figure("a1-14-problem-lie-fourteen", size=(FULL, 2.2), aspect="auto", kind="graph",
        alt="A chart of twenty days with the middle at 10.08 and limits at 9.76 and 10.40 milligram in a litre. The first twelve points lie below the middle, between 9.94 and 10.06, and the last eight above it, between 10.16 and 10.25. "
            "All are inside the limits.")
def lie(c):
    page(c, FULL, 2.2)
    g = Chart(c, (1.3, 1.5, 13.2, 5.0), 20, mid=MID, s=S, warn=False, reach=3.6)
    g.points(VALUES, r=0.095)
    for v, t in ((MID + 3 * S, "10.40"), (MID, "10.08"), (MID - 3 * S, "9.76")):
        words(c, (1.15, g.y(v)), t, pos="left", colour="ink" if t == "10.08" else LIMIT)
    for day in (1, 5, 10, 15, 20):
        words(c, (g.x(day), 1.15), str(day))
    words(c, (1.3, 5.3), "mg/L", pos="right", colour="mutedtext")
    words(c, (13.2, 0.75), "day", pos="left", colour="mutedtext")
    words(c, (1.3, 0.4), "``All twenty points lie inside three standard deviations.''", pos="right")
