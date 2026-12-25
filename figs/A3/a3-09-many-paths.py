"""A3, Chapter 9, fig:clm-paths. Three ways round the grains."""

from _a3_09 import FIRST, GRAIN, SECOND, STEEL, THIRD, math, np, page, tint, words
from chb.figlib import FULL, figure

H = 2.7


@figure("a3-09-many-paths", size=(FULL, H), kind="drawing",
        alt="Grains packed between two walls. Three lines start together at the left. The first one stays in one lane and arrives first at the "
            "right. The second one changes its lane twice. The third one goes up and down many times and is far behind.")
def draw(c):
    page(c, FULL, H)
    a, r, h = 1.12, 0.46, 1.12 * 0.866
    lane = lambda j, x: 1.35 + h * (j + 0.5) + (-1) ** j * 0.17 * math.cos(2 * math.pi * (x - 1.4) / a)
    for j in range(5):
        for k in range(11):
            x = 1.4 + a * (k + (0.5 if j % 2 else 0))
            if x < 12.6:
                c.circle((x, 1.35 + j * h), r, fill=tint(GRAIN, 0.45), color=GRAIN, width=0.9)
    c.segment((0.6, 0.8), (13.0, 0.8), color=STEEL, width=1.6)
    c.segment((0.6, 5.85), (13.0, 5.85), color=STEEL, width=1.6)


    def way(turns, x1, ink, dash):
        pts, j = [(0.8, lane(turns[0][0], 1.4 + a / 2))], turns[0][0]
        x = 1.0
        for to, at in turns[1:]:
            pts += [(u, lane(j, u)) for u in np.arange(x, at, 0.05)]
            step = 1 if to > j else -1
            while j != to:
                pts.append((at, lane(j + step, at)))
                j += step
            x = at
        pts += [(u, lane(j, u)) for u in np.arange(x, x1, 0.05)]
        c.path(pts, color=ink, width=2.0, dash=dash)
        c.arrow(pts[-2], (pts[-1][0] + 0.12, pts[-1][1]), color=ink, width=2.0)


    way([(3, 0)], 12.6, FIRST, "solid")
    way([(2, 0), (1, 1.4 + 3.5 * a), (2, 1.4 + 6 * a)], 10.9, SECOND, "densely dashed")
    way([(0, 0), (1, 1.4 + 2 * a - a / 2), (0, 1.4 + 3 * a - a / 2), (1, 1.4 + 5.5 * a), (0, 1.4 + 6.5 * a)], 9.2, THIRD, "densely dotted")
    words(c, 0.7, 6.3, "one time, three ways, and three places", pos="right")
