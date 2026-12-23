"""A1, Chapter 14, fig:qua-lab-chart. An example of the home lab with invented numbers, and an empty chart for the reader."""

from _a1_14 import ANALYTE, Chart, TITRANT, page, words

from chb.figlib import FULL, figure

FIRST = (0.003, -0.012, 0.008, 0.018, -0.007, -0.016, 0.011, 0.001, -0.017, 0.011)
NEXT = (-0.004, 0.013, -0.011, 0.006) + tuple(0.04 + v for v in (0.007, -0.009, 0.014, 0.002, -0.013, 0.007))      # the strip stays until day 20
S = 0.012
assert round(sum(FIRST), 3) == 0 and round((sum(v * v for v in FIRST) / 9) ** 0.5, 3) == S and [k for k, v in enumerate(NEXT) if v > 3 * S] == [4, 6, 7, 9]


@figure("a1-14-lab-morning-chart", size=(FULL, 3.2), aspect="auto", kind="graph",
        alt="Above, a chart of twenty mornings. The first ten points lie between minus 0.017 and plus 0.018 gram, with limits at 0.036 gram on both sides. From day 15 all six points lie high, around plus 0.04, and four of them are outside. Below, an empty chart with "
            "twenty days and a middle line, for the points of the reader.")
def mornings(c):
    page(c, FULL, 3.2)
    g = Chart(c, (1.5, 4.3, 13.2, 7.4), 20, s=S, reach=5.2)
    g.points(FIRST + NEXT, r=0.095)
    for k, t in ((3, "$+0.036$"), (0, "0"), (-3, "$-0.036$")):
        words(c, (1.35, g.y(k * S)), t, pos="left")
    x = (g.x(10) + g.x(11)) / 2
    c.segment((x, 4.3), (x, 7.4), color="muted", width=0.9, dash="dashed")
    words(c, ((1.5 + x) / 2, 7.75), "ten mornings set the lines", colour="mutedtext")
    words(c, ((13.2 + x) / 2, 7.75), "ten mornings of watch", colour="mutedtext")
    words(c, (g.x(15) - 0.3, g.y(0.047)), "the strip", pos="left", colour=TITRANT)
    c.polygon([(1.5, 0.95), (13.2, 0.95), (13.2, 3.7), (1.5, 3.7)], fill="white", color="muted", width=0.8)
    for day in range(1, 21):
        c.segment((g.x(day), 0.95), (g.x(day), 3.7), color="light", width=0.5)
        if day in (1, 5, 10, 15, 20):
            words(c, (g.x(day), 0.6), str(day))
    for k in range(1, 6):
        c.segment((1.5, 0.95 + 2.75 * k / 6), (13.2, 0.95 + 2.75 * k / 6), color="ink" if k == 3 else "light", width=0.9 if k == 3 else 0.5)
    words(c, (1.35, 2.32), "middle", pos="left")
    words(c, (0.1, 7.75), "gram", pos="right", colour="mutedtext")
    words(c, (1.35, 3.4), "yours", pos="left", colour="mutedtext")
    words(c, (13.2, 0.2), "morning", pos="left", colour="mutedtext")
