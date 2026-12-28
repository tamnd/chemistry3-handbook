"""T3, Chapter 7, fig:cgr-lignin-in-the-way. The wall of a plant cell as an idea: bundles, winding chains and a filling between them."""

from _t3 import FILL, MAIN, MARK, ROUND, page, tint, words
from _t3_07 import SOIL, YOUNG, math, random

from chb.figlib import FULL, figure


@figure("t3-07-lignin-in-the-way", size=(FULL, 3.0), kind="drawing",
        alt="Three thick bundles of straight lines run from left to right. Thin wavy chains wind round them. A brown filling lies "
            "in all the gaps between them.")
def views(c):
    page(c, FULL, 3.0)
    x0, x1 = 0.4, 9.4
    c.polygon([(x0, 0.6), (x1, 0.6), (x1, 7.0), (x0, 7.0)], fill=tint(SOIL, 0.6), color=None, layer=FILL)
    rnd = random.Random(7)
    for _ in range(260):
        x, y, a = rnd.uniform(x0 + 0.2, x1 - 0.2), rnd.uniform(0.75, 6.85), rnd.uniform(0, math.pi)
        d = (0.1 * math.cos(a), 0.1 * math.sin(a))
        c.segment((x - d[0], y - d[1]), (x + d[0], y + d[1]), color=SOIL, width=0.7, layer=FILL)
    MID = (1.6, 3.8, 6.0)
    for m in MID:
        c.polygon([(x0, m - 0.5), (x1, m - 0.5), (x1, m + 0.5), (x0, m + 0.5)], fill="white", color=None, layer=MAIN)
        for k in range(6):
            y = m - 0.4 + 0.16 * k
            c.segment((x0, y), (x1, y), color=YOUNG, width=2.2, layer=MAIN)
    for m, p in zip(MID, (0.0, 1.4, 2.6)):
        c.path([(x0 + (x1 - x0) * i / 160, m + 0.72 * math.sin(p + 0.105 * i)) for i in range(161)], color=ROUND, width=1.5, layer=MARK)
    for y, t, ink, to in ((6.0, ["cellulose,", "in bundles"], YOUNG, 6.0), (4.55, ["another kind", "of sugar chain"], ROUND, None), (2.7, ["lignin,", "in the gaps"], SOIL, 2.7)):
        words(c, 10.2, y, t, pos="right", colour=ink)
        if to:
            c.segment((9.45, to), (10.1, to), color=ink, width=0.9)
    ye = 3.8 + 0.72 * math.sin(1.4 + 0.105 * 160)
    c.segment((9.45, ye), (10.1, 4.45), color=ROUND, width=0.9)
    words(c, 13.2, 0.45, "not to scale", pos="left", colour="mutedtext")
