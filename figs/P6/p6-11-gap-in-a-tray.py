"""P6, Chapter 11, fig:rdf-gap. Two large balls among small ones, far apart and touching."""

from _p6_11 import BACK, ENERGY, FILL, FULL, GREY, MANY, WAY, arrow, dist, page, rect, scatter, tint, words

from chb.figlib import figure


@figure("p6-11-gap-in-a-tray", size=(FULL, 2.7), kind="drawing",
        alt="Two boxes with many small balls and two large ones. Around each large ball there is a coloured band that no "
            "middle of a small ball can enter. On the left the two bands are apart. On the right the large balls touch, their "
            "bands overlap, and arrows show small balls that push from outside.")
def fig(c):
    page(c, FULL, 2.7)
    R, r = 0.85, 0.2
    for x0, gap, name in ((0.4, 3.1, "apart: two closed rooms"), (7.0, 1.7, "together: the closed rooms overlap")):
        mid = [(x0 + 3.0 - gap / 2, 3.9), (x0 + 3.0 + gap / 2, 3.9)]
        rect(c, x0, 1.2, x0 + 6.0, 6.6, color=GREY, width=1.0)
        for m in mid:
            c.circle(m, R + r, color=None, fill=tint(MANY, 0.7), layer=BACK)
        for m in mid:
            c.circle(m, R, color=MANY, width=1.2, fill=tint(MANY, 0.25), layer=FILL)
        for q in scatter(12, (x0 + r + 0.05, 1.45, x0 + 5.95 - r, 6.35), 2 * r + 0.03):
            if all(dist(q, m) > R + r + 0.02 for m in mid):
                c.circle(q, r, color=WAY, width=0.7, fill=tint(WAY, 0.7), layer=FILL)
        if gap < 2:
            for s, m in ((-1, mid[0]), (1, mid[1])):
                arrow(c, (m[0] + s * 1.95, 3.9), (m[0] + s * 1.02, 3.9), color=ENERGY, width=2.0)
        words(c, x0 + 3.0, 0.65, name)
