"""F7, Chapter 13, fig:wlp-screw. Four screw axes of the orders 3 and 6 with a body at each place."""

import math

from _f7_13 import STEP, TURN, page

from chb.figlib import FULL, figure

ORANGE, SHADE = "#F59E0B", "#FCD9A0"


@figure("f7-13-screw-in-a-crystal", size=(FULL, 3.3), kind="drawing",
        alt="Four upright axes with small balls round them, over two cells. For 3 1 the balls climb by one third of the cell with each turn by 120 degrees, for 3 2 by two thirds, which gives a staircase of the other hand. For 6 1 they climb by one sixth with each turn by 60 degrees, and for 6 3 by one half, so that two balls stand at each height.")
def f(c):
    page(c, FULL, 3.3)
    H, R = 2.75, 1.05
    for k, (n, m) in enumerate(((3, 1), (3, 2), (6, 1), (6, 3))):
        x, y0 = 1.75 + 3.32 * k, 1.75
        def at(w, h, x=x):
            t = math.radians(w - 90)
            return (x + R * math.cos(t), y0 + H * h + 0.22 * R * math.sin(t))
        hand = -1 if m * 2 > n else 1
        rise = min(m, n - m) / n
        c.segment((x, 1.1), (x, 7.75), color=TURN, width=1.2, dash="dashed")
        path = [(hand * w, w * n / 360 * rise) for w in range(0, round(720 / n / rise) + 1, 6)]
        for (w, h), (v, g) in zip(path, path[1:]):
            back = math.sin(math.radians((w + v) / 2 - 90)) > 0
            c.segment(at(w, h), at(v, g), color="light" if back else "muted", width=1.1 if back else 1.8)
        places = sorted({(360 // n * i % 360, round((i * m / n) % 1 + j, 6)) for i in range(n) for j in (0, 1, 2) if (i * m / n) % 1 + j <= 2 + 1e-9})
        assert len(places) == 2 * n + sum((i * m / n) % 1 == 0 for i in range(n))
        for w, h in sorted(places, key=lambda q: -math.sin(math.radians(q[0] - 90))):
            first = (w, h) in ((0, 0.0), (360 // n, round(m / n, 6)))
            back = math.sin(math.radians(w - 90)) > 0.2
            c.circle(at(w, h), 0.16 if back else 0.2, color="ink", fill=STEP if first else SHADE if back else ORANGE, width=0.7)
        for j in (0, 1, 2):
            c.segment((x - 1.42, y0 + H * j), (x - 1.24, y0 + H * j), color="ink", width=1.0)
        c.label((x, 0.55), rf"{n}_{m}", pos="center")
    c.segment((0.33, 1.75), (0.33, 1.75 + H), color="ink", width=0.9)
    c.label((0.16, 1.75 + H / 2), "c", pos="center")
