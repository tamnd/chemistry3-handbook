"""T4, Chapter 1, Section 3. The Rhine between Mannheim and Ludwigshafen, as an idea without a scale."""

import math

from _t4_01 import FILL, FULL, GREY, MAUVE, WATER, WRONG, arrow, cross, figure, page, rect, tint, words, works

COLOURS = "real"
H = 2.75


@figure("t4-01-a-town-says-no", size=(FULL, H), kind="map",
        alt="A map drawn as an idea. The Rhine runs from the bottom to the top. On the right bank lies Mannheim with square blocks of houses, and a cross stands at a piece of land there. A dotted arrow leads over the river to the left bank, where a works stands at Ludwigshafen. Its smoke drifts back over the river.")
def way(c):
    page(c, FULL, H)
    mid = lambda y: 6.5 + 0.55 * math.sin(0.62 * y + 0.4)
    ys = [7.0 * k / 40 for k in range(41)]
    left, right = [(mid(y) - 0.85, y) for y in ys], [(mid(y) + 0.85, y) for y in ys]
    c.path(left + right[::-1], closed=True, color=None, width=0, fill=tint(WATER, 0.68), layer=FILL)
    c.path(left, color=WATER, width=1.0)
    c.path(right, color=WATER, width=1.0)
    c.path([(mid(y), y) for y in (0.5, 0.8, 1.1, 1.4, 1.7)], color=WATER, width=1.4, arrow="->")
    words(c, mid(2.15), 2.15, "Rhine", colour=WATER)
    for i in range(6):
        for j in range(4):
            if (i, j) != (0, 2):
                rect(c, 9.3 + 0.62 * i, 2.6 + 0.62 * j, 9.78 + 0.62 * i, 3.08 + 0.62 * j, width=0.7, fill=tint("#A65E45", 0.6))
    words(c, 11.1, 5.55, "Mannheim")
    words(c, 11.1, 2.1, "right bank", colour="mutedtext")
    rect(c, 8.0, 3.75, 8.95, 4.65, colour=GREY, width=1.2, dash="dashed")
    cross(c, 8.47, 4.2, 0.26, WRONG, 2.4)
    words(c, 10.7, 1.0, ["April 1865: the firm wants land here,", "and does not get it"])
    works(c, 1.6, 3.4, 1.15, smoke=False)
    words(c, 2.95, 5.95, "Ludwigshafen")
    words(c, 2.95, 2.9, "left bank", colour="mutedtext")
    words(c, 2.75, 1.0, ["the works is built here"])
    arrow(c, [(7.9, 3.95), (4.6, 3.95)], colour=MAUVE, width=2.0, dash="dashed")
    for x, y, r in ((4.15, 5.7, 0.14), (4.6, 5.95, 0.2), (5.25, 6.15, 0.26), (6.05, 6.3, 0.31), (7.0, 6.4, 0.34), (8.0, 6.45, 0.36)):
        c.circle((x, y), r, color=None, width=0, fill=tint(GREY, 0.45))
    words(c, 9.9, 6.45, "and the smoke?", colour=GREY)
