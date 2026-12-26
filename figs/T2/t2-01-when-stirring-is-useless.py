"""T2, Chapter 1, fig:stw-when-stirring-is-useless. A round grain with crooked pores in a stream, and one molecule on its way out."""

from _t2 import MOLECULES, STILL, WATER, tint, words
from _t2_01 import BACK, MARK, math, page, random

from chb.figlib import FULL, figure


@figure("t2-01-when-stirring-is-useless", size=(FULL, 2.8), kind="drawing",
        alt="A round brown grain with crooked pores lies in a stream. Blue arrows of the flow go round it. In a pore a crooked green "
            "path leads from the middle to the outside.")
def views(c):
    page(c, FULL, 2.8)
    m, n, r = 5.0, 3.6, 2.25
    c.circle((m, n), r, fill=tint(STILL, 0.62), color=STILL, width=1.4, layer=BACK)
    for s, k in ((1, 1.0), (-1, 1.0), (1, 1.32), (-1, 1.32)):
        pts = []
        for j in range(61):
            x = -4.4 + 8.8 * j / 60
            pts.append((m + x, n + s * (0.42 * (k > 1.1) + 0.55 + (r - 0.25) * (1.12 if k > 1.1 else k) * math.exp(-(x / 2.7) ** 2))))
        c.path(pts, color=WATER, width=1.3, arrow="->")
    pores = (((0, 0), (0.5, 0.35), (0.7, 0.95), (1.25, 1.1), (1.5, 1.68)), ((0, 0), (0.75, -0.2), (1.2, 0.15), (1.7, -0.1), (2.25, 0.0)),
             ((0, 0), (-0.55, 0.4), (-0.6, 1.0), (-1.1, 1.3), (-1.2, 1.9)), ((0, 0), (-0.7, -0.15), (-1.3, 0.1), (-1.6, -0.3), (-2.22, -0.3)),
             ((0, 0), (0.1, -0.7), (-0.35, -1.2), (-0.1, -1.7), (-0.3, -2.23)), ((0.1, -0.7), (0.75, -1.0), (1.0, -1.55), (1.4, -1.76)))
    for p in pores:
        c.path([(m + a, n + b) for a, b in p], color=tint(WATER, 0.75), width=7.0, layer=BACK)
    rng = random.Random(7)
    walkway = [(0.05, 0.02)]
    for a, b in zip(pores[1][:-1], pores[1][1:]):
        for j in range(1, 6):
            walkway.append((a[0] + (b[0] - a[0]) * j / 5 + rng.uniform(-0.06, 0.06), a[1] + (b[1] - a[1]) * j / 5 + rng.uniform(-0.08, 0.08)))
    c.path([(m + a, n + b) for a, b in walkway], color=MOLECULES, width=1.2, layer=MARK)
    c.circle((m, n), 0.09, fill=MOLECULES, color=MOLECULES, width=0.5, layer=MARK)
    c.segment((m + 2.0, n - 0.05), (9.7, 3.0), color=MOLECULES, width=0.6)
    words(c, 9.8, 5.6, ["outside:", "the flow is fast"], pos="right", colour=WATER)
    words(c, 9.8, 2.8, ["in the pores:", "the water stands still,", "and only the coin works"], pos="right", colour=MOLECULES)
