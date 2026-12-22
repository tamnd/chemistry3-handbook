"""P1, Chapter 5, fig:lin-levels-spread. Three levels of a free atom, and what becomes of them when many atoms come close. A
drawing of the idea, not a calculation for one element."""

import math

from _p1_05 import NIGHT, colour

from chb.figlib import BACK, FULL, figure, tint

COLOURS = "real"   # dark mode of the site keeps them

LEVELS = ((0.5, 0.42), (2.0, 0.55), (2.95, 0.62))      # height, half width at the end


def spread(x):
    """How far the levels have spread, from 0 (far apart) to 1 (touching), at the place x from 0 to 1."""
    return 1 / (1 + math.exp(-(x - 0.62) * 14))


@figure("p1-05-levels-spread", size=(FULL, 2.5), kind="drawing",
        alt="On the left, atoms far apart have three sharp levels. Toward the right the atoms come closer, and each level "
            "splits into many levels that spread out into a broad band. A strip beside the left end has three bright lines. "
            "A strip beside the right end has all colours.")
def levels_spread(c):
    xa, xb, m, n = 2.7, 9.9, 9, 80
    for y, w in LEVELS:
        top = [(xa + (xb - xa) * i / n, y + w * spread(i / n)) for i in range(n + 1)]
        low = [(xa + (xb - xa) * i / n, y - w * spread(i / n)) for i in range(n + 1)]
        c.polygon(top + low[::-1], color=None, fill=tint("#6B7280", 0.8), layer=BACK)
        for j in range(m):
            k = -1 + 2 * j / (m - 1)
            c.path([(xa + (xb - xa) * i / n, y + k * w * spread(i / n)) for i in range(n + 1)], color="ink", width=0.6)
    c.arrow((xa, -0.35), (xb, -0.35), color="ink", width=0.8)
    c.text((xa, -0.35), "atoms far apart", pos="below right", gap=4, size="footnotesize")
    c.text((xb, -0.35), "atoms that touch", pos="below left", gap=4, size="footnotesize")
    c.text((xa + 0.1, 3.75), "energy of the levels", pos="right", gap=0, size="footnotesize")
    for x, w in ((xa + 0.35, 0), (xa + 0.65, 1), (xa + 0.95, 2)):
        a, b = ((0, 1), (0, 2), (1, 2))[w]
        c.arrow((x, LEVELS[b][0] - 0.02), (x, LEVELS[a][0] + 0.03), color=colour((520, 440, 640)[w], 0.9), width=1.6)
    for x0, title in ((0.1, "a thin gas"), (10.9, "a hot wire")):
        c.text((x0 + 0.8, 3.45), title, pos="above", gap=3, size="footnotesize")
    c.polygon([(0.1, 0), (1.7, 0), (1.7, 3.4), (0.1, 3.4)], color=None, fill=NIGHT, layer=BACK)

    def yy(w):
        return 3.4 * (750 - w) / 370

    for w in (520, 440, 640):
        c.segment((0.1, yy(w)), (1.7, yy(w)), color=colour(w, 0.95), width=1.8)
    for i in range(148):
        a, b = 380 + 2.5 * i, 382.5 + 2.5 * i
        c.polygon([(10.9, yy(a)), (12.5, yy(a)), (12.5, yy(b) - 0.01), (10.9, yy(b) - 0.01)], color=None,
                  fill=colour((a + b) / 2, 1.0), layer=BACK)
