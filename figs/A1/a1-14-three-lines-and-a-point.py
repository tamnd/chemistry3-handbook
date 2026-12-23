"""A1, Chapter 14, fig:qua-chart. The parts of a control chart. The numbers are invented."""

from _a1_14 import ANALYTE, Chart, GREY, LIMIT, page, words

from chb.figlib import FULL, figure

VALUES = (0.5, -0.8, 1.1, 0.2, -1.6, 0.7, -0.3, 1.8, -0.6, 0.0, -1.2, 0.9, 0.4, -0.5, 3.5, -0.2, 0.6, -1.0, 0.3, 1.2)
assert [v for v in VALUES if abs(v) > 3] == [3.5]


@figure("a1-14-three-lines-and-a-point", size=(FULL, 2.4), aspect="auto", kind="graph",
        alt="Twenty points in the order of the days between two red lines. A black line is the middle, the red lines lie three standard deviations above and below it, and two dotted lines at two. The point of day "
            "15 lies above the upper red line and has a ring.")
def chart(c):
    page(c, FULL, 2.4)
    g = Chart(c, (0.2, 0.95, 9.9, 5.9), 20)
    at = g.points(VALUES, r=0.09)
    for k, t, ink in ((3, "upper limit, $\\bar x + 3s$", LIMIT), (2, "warning, $\\bar x + 2s$", "mutedtext"), (0, "the middle, $\\bar x$", "ink"), (-2, "warning, $\\bar x - 2s$", "mutedtext"),
                      (-3, "lower limit, $\\bar x - 3s$", LIMIT)):
        words(c, (10.05, g.y(k)), t, pos="right", colour=ink)
    words(c, (at[14][0] - 0.3, at[14][1]), "day 15: stop and look", pos="left", colour=LIMIT)
    c.arrow((0.3, 0.6), (9.9, 0.6), color="muted", width=0.8)
    words(c, (9.85, 0.28), "days", pos="left", colour="mutedtext")
    words(c, (0.3, 0.28), "one point for each control sample", pos="right", colour=ANALYTE)
