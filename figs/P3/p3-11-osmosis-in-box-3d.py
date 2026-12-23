"""P3, Chapter 11, fig:osm-box. A box with a wall that has gaps: water on both sides, sugar on one."""

import random

from _p3_11 import HEAT, STRUT, SUGAR, WATER, tint

from chb.figlib import WIDE, figure

W, D, H = 3.0, 2.0, 2.0                                     # half the length, half the depth, the height


@figure("p3-11-osmosis-in-box-3d", size=(WIDE, 2.9), aspect="equal", kind="particles", view=(-64.0, 17.0),
        alt="A box in space with an upright wall in its middle. The wall is made of strips with gaps between them. Many small green balls, the water, are on both sides. Large red balls, the sugar, are only on the right. One arrow through the wall goes to the right and a shorter one to the left.")
def box(c):
    rng = random.Random(12)
    floor = [(-W, -D, 0), (W, -D, 0), (W, D, 0), (-W, D, 0)]
    c.path(floor, closed=True, fill=tint("#475569", 0.9), color="muted", width=0.8)
    c.path([(-W, D, 0), (W, D, 0), (W, D, H), (-W, D, H)], closed=True, fill=tint("#475569", 0.95), color="muted", width=0.8)
    c.path([(-W, -D, 0), (-W, D, 0), (-W, D, H), (-W, -D, H)], closed=True, fill=tint("#475569", 0.93), color="muted", width=0.8)
    big, small = [], []
    while len(big) < 7:
        p = (rng.uniform(0.55, W - 0.4), rng.uniform(-D + 0.4, D - 0.4), rng.uniform(0.35, H - 0.35))
        if all(sum((a - b) ** 2 for a, b in zip(p, q)) > 0.85 ** 2 for q in big):
            big.append(p)
    for side, n in ((-1, 30), (1, 20)):
        got = 0
        while got < n:
            p = (side * rng.uniform(0.3, W - 0.2), rng.uniform(-D + 0.2, D - 0.2), rng.uniform(0.15, H - 0.15))
            if all(sum((a - b) ** 2 for a, b in zip(p, q)) > 0.36 ** 2 for q in small) and all(sum((a - b) ** 2 for a, b in zip(p, q)) > 0.5 ** 2 for q in big):
                small.append(p)
                got += 1
    def balls(keep):
        """The balls of one side, the far ones first."""
        items = [(p, 0.3, SUGAR) for p in big if keep(p)] + [(p, 0.12, WATER) for p in small if keep(p)]
        for (x, y, z), r, col in sorted(items, key=lambda i: -i[0][1] + 0.3 * i[0][0]):
            q = c.P((x, y, z))
            c.circle((float(q[0]), float(q[1])), r, n=40, fill=tint(col, 0.25), color="ink", width=0.6)
            c.circle((float(q[0]) - 0.3 * r, float(q[1]) + 0.32 * r), 0.26 * r, n=20, fill=tint(col, 0.75), color=None)
    balls(lambda p: p[0] < 0)
    m = 7
    for k in range(m):                                       # the strips of the wall, the far one first
        y1 = D - 2 * D * k / m - 0.06
        y0 = y1 - 2 * D / m + 0.24
        c.path([(0, y0, 0), (0, y1, 0), (0, y1, H), (0, y0, H)], closed=True, fill=tint("#334155", 0.45), color="ink", width=0.8, opacity=0.9)
    balls(lambda p: p[0] > 0)
    for a, b in (((-W, -D, H), (W, -D, H)), ((W, -D, 0), (W, -D, H)), ((-W, -D, 0), (-W, -D, H)), ((W, D, 0), (W, D, H)), ((W, -D, H), (W, D, H)), ((-W, -D, H), (-W, D, H)), ((-W, D, H), (W, D, H)), ((-W, -D, 0), (W, -D, 0))):
        c.path([a, b], color="muted", width=0.8)
    c.arrow3((-1.0, -D, 1.35), (0.95, -D, 1.35), color=HEAT, width=2.0)
    c.arrow3((0.7, -D, 0.75), (-0.6, -D, 0.75), color=HEAT, width=1.2)
    c.text((-1.7, -D, 0), STRUT + "water", color=WATER, pos="below", gap=5)
    c.text((1.6, -D, 0), STRUT + "sugar water", color=SUGAR, pos="below", gap=5)
