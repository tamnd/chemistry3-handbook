"""S14, Chapter 10, fig:ice-climbs-in-paper. Water that creeps upward between two fibres of cellulose."""

import math

from _s14 import MARK, page
from _s14_10 import HALF, WET, dots, water

from chb.figlib import BACK, FULL, figure, tint
from chb.figlib import chem as ch

FIBRE = "#C8B27A"
LEFT, RIGHT = 2.3, 11.16                           # the inner edges of the two fibres


def group(c, x, y, side):
    """An OH group on a fibre: O near the fibre, H toward the water. Gives the place of H."""
    o, h = (x + side * 0.42, y), (x + side * 0.98, y - 0.12)
    c.segment((x, y), o, width=2.2)
    c.segment(o, h, width=2.2)
    ch.atom(c, h, "H", r=0.19)
    ch.atom(c, o, "O", r=0.27)
    return h


@figure("s14-10-climbs-in-paper", size=(FULL, 3.0), kind="particles",
        alt="Two fibres stand upright with OH groups along their edges. Between them are molecules of water. Dotted lines go from the OH groups to the nearest molecules, and from these "
            "to the next ones. The top of the water is higher at the fibres than in the middle, and two arrows go up there.")
def paper(c):
    page(c, FULL, 3.0)
    mid = (LEFT + RIGHT) / 2
    top = lambda x: 5.6 + 1.1 * ((x - mid) / (mid - LEFT)) ** 2  # noqa: E731
    xs = [LEFT + (RIGHT - LEFT) * k / 40 for k in range(41)]
    c.path([(x, top(x)) for x in xs] + [(RIGHT, 0.3), (LEFT, 0.3)], closed=True, fill=tint(WET, 0.88), color=None, layer=BACK)
    c.path([(x, top(x)) for x in xs], color=WET, width=1.3)
    for a, b in ((1.1, LEFT), (RIGHT, RIGHT + 1.2)):
        c.polygon([(a, 0.3), (b, 0.3), (b, 6.95), (a, 6.95)], fill=tint(FIBRE, 0.35), width=1.1)
        for k in range(3):
            c.path([(a + 0.25 + 0.35 * k + 0.06 * math.sin(1.3 * t + k), 0.3 + 0.3325 * t) for t in range(21)], color="#8A7338", width=0.6, smooth=True)
    rows = (0.95, 2.35, 3.75, 5.15, 6.55)
    hs = {(k, s): group(c, LEFT if s > 0 else RIGHT, y, s) for k, y in enumerate(rows) for s in (1, -1)}
    # Next to a fibre each molecule takes two (from the fibre and from below) and gives two (upward and to the middle).
    look = {"r": 0.29, "long": 0.58, "width": 2.4}
    for k, y in enumerate(rows[:4]):
        m = (mid, y - 0.1 - (mid - LEFT - 2.05) * math.tan(math.radians(14.5)))
        for s in (1, -1):
            q = (LEFT + 2.05 if s > 0 else RIGHT - 2.05, y - 0.1)
            g = water(c, q, 90 - s * HALF, **look)
            up, flat = max(g, key=lambda p: p[1]), min(g, key=lambda p: p[1])
            dots(c, hs[k, s], q, 0.19, 0.29, r=0.045, gap=0.15)
            if k < 3:
                dots(c, up, (q[0], q[1] + 1.4), 0.19, 0.29, r=0.045, gap=0.15)
            if k:
                dots(c, flat, m, 0.19, 0.29, r=0.045, gap=0.15)
        if k:
            water(c, m, 90, **look)
    for s, x in ((1, LEFT + 1.75), (-1, RIGHT - 1.75)):
        c.arrow((x, 6.35), (x - s * 0.1, 7.25), color=MARK, width=2.2)
    c.text(((1.1 + LEFT) / 2, 7.25), "fibre", size="small")
    c.text((RIGHT + 0.6, 7.25), "fibre", size="small")
    c.text((mid, 6.7), "the edge climbs", size="small", color=MARK)
