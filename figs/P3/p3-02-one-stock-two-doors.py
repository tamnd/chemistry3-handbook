"""P3, Chapter 2, fig:acc-two-doors. A room with one stock and two doors: heat and work."""

import random
from math import cos, pi, sin

from _p3 import HEAT, STOCK, STRUT, WORK, page, tint

from chb.figlib import FULL, figure

W, H = FULL, 2.5


@figure("p3-02-one-stock-two-doors", size=(W, H), kind="drawing",
        alt="A room with the stock U in it and two doors. Through the left door comes heat, q: small arrows in all directions, without order, because of a difference in temperature. Through the right door comes "
            "work, w: arrows that all point one way, because something is pushed. Inside there is only one kind of coin.")
def doors(c):
    page(c, W, H)
    x0, x1, y0, y1 = 4.5, 8.96, 0.9, 4.7
    c.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], fill=tint(STOCK, 0.92), color=None)
    for x in (x0, x1):
        c.segment((x, y0), (x, 1.75), color="ink", width=2.6)
        c.segment((x, 3.35), (x, y1), color="ink", width=2.6)
    c.segment((x0, y0), (x1, y0), color="ink", width=2.6)
    c.segment((x0, y1), (x1, y1), color="ink", width=2.6)
    c.text((6.73, 4.2), STRUT + r"the stock $U$")
    for row, n in enumerate((6, 5, 4)):
        for k in range(n):
            x = 6.73 + 0.42 * (k - (n - 1) / 2)
            c.circle((x, 1.35 + 0.4 * row), 0.18, color=STOCK, width=0.8, fill=tint("#CA8A04", 0.4), n=28)
    c.text((6.73, 2.95), STRUT + "one kind of coin", color="mutedtext")
    rng = random.Random(5)
    for i in range(4):
        for j in range(4):
            x, y, a = 1.35 + 0.72 * i, 1.75 + 0.5 * j, rng.uniform(0, 2 * pi)
            c.arrow((x - 0.2 * cos(a), y - 0.2 * sin(a)), (x + 0.2 * cos(a), y + 0.2 * sin(a)), color=HEAT, width=0.9)
            c.arrow((12.1 - 0.72 * i + 0.25, y), (12.1 - 0.72 * i - 0.25, y), color=WORK, width=0.9)
    c.arrow((3.95, 2.5), (5.15, 2.5), color=HEAT, width=2.4)
    c.arrow((9.5, 2.5), (8.3, 2.5), color=WORK, width=2.4)
    c.text((2.4, 4.2), STRUT + "heat, $q$", color=HEAT)
    c.text((2.4, 0.75), STRUT + "from hot to cold,", color="mutedtext")
    c.text((2.4, 0.32), STRUT + "no order", color="mutedtext")
    c.text((11.05, 4.2), STRUT + "work, $w$", color=WORK)
    c.text((11.05, 0.75), STRUT + "a push,", color="mutedtext")
    c.text((11.05, 0.32), STRUT + "all in one direction", color="mutedtext")
    c.text((6.73, 5.45), r"$\Delta U = q + w$")
