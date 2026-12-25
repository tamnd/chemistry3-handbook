"""A3, Chapter 8, fig:ppr-diary. A way of twelve stops with chance lengths, and the way of the water."""

from _a3_08 import FIRST, WATER, diary, model, page, plot, spot, words

from chb.figlib import FULL, figure

H = 3.4
WAY = diary(0.40, 12, 15, 60, 11)


@figure("a3-08-one-molecule-diary", size=(FULL, H), kind="graph",
        alt="Way against time for 15 minutes. A dashed line for the water rises evenly to 60 mm. The way of one molecule is a staircase below it: its rising pieces"
            " are parallel to the dashed line, and its twelve level pieces have very different lengths. It ends at 24 mm.")
def one(c):
    page(c, FULL, H)
    f = plot(c, (1.4, 1.35, 12.3, 7.6), (0, 15), (0, 60), range(0, 16, 3), range(0, 61, 12), "time in minutes", "way in mm")
    c.segment(spot(f, 0, 0), spot(f, 15, 60), color=WATER, width=1.4, dash="dashed")
    c.path([spot(f, *p) for p in WAY], color=FIRST, width=2.0)
    p = spot(f, 9.3, 45)
    words(c, p[0], p[1], "the water", WATER, "left")
    stops = sorted(((WAY[k + 1][0] - WAY[k][0], k) for k in range(1, len(WAY) - 1, 2)), reverse=True)
    k = stops[0][1]
    p = spot(f, (WAY[k][0] + WAY[k + 1][0]) / 2, WAY[k][1])
    words(c, p[0], p[1] - 0.4, "held", FIRST)
    p = spot(f, 15, 24)
    words(c, p[0] - 0.1, p[1] + 0.4, "24 mm", FIRST, "left")
    model(c, 12.3, 8.2)
