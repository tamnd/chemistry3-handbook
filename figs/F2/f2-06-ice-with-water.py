"""F2, Chapter 6, fig:bat-ice-with-water. A flask on lumps of ice with air between them, and the same flask in lumps with water."""

import random

from _f2_06 import COLD, HOT, cross, dish, good, hung, tint

from chb.figlib import FULL, figure


def lump(c, x, y, r, rnd, seen=1.0):
    import math
    pts = [(x + r * (1 + rnd.uniform(-0.1, 0.12)) * math.cos(math.radians(a)), y + r * (1 + rnd.uniform(-0.1, 0.12)) * math.sin(math.radians(a))) for a in range(20, 380, 60)]
    c.path(pts, closed=True, fill="#F4F9FC", color=tint(COLD, 0.1), width=0.8)


@figure("f2-06-ice-with-water", size=(FULL, 2.7), panels=2, kind="drawing",
        alt="Two dishes with a round flask. On the left the flask lies on lumps of ice with air between them, and only a few short arrows show heat, at the points where a lump touches the glass. "
            "On the right water fills the space between the lumps up to the level of the liquid in the flask, and arrows for the heat go out all round the glass.")
def ice(a, b):
    import math
    for c, cap in ((a, "ice only"), (b, "ice with water")):
        rnd = random.Random(12)
        c.view(-9.5, 9.5, -0.4, 13.6)
        c.caption = cap
        r, lift = 3.95, 1.9
        if c is a:
            c.path([(-7, 0.2), (7, 0.2), (7, 5.6), (-7, 5.6)], closed=True, color=None, fill="white")
            dish(c, 0, 0, r=7, h=6.4, level=5.6, fill="white", line="#FFFFFF")
        else:
            dish(c, 0, 0, r=7, h=6.4, level=5.6, line=COLD)
        mid = (0, lift + r)
        got = []
        for _ in range(30000):
            q = rnd.uniform(0.62, 0.85)
            x, y = rnd.uniform(-6.3, 6.3), rnd.uniform(0.9, 5.3)
            if math.hypot(x - mid[0], y - mid[1]) < r + q * 1.02 or y - q < 0.2:
                continue
            if all(math.hypot(x - u, y - v) > (q + s) * 0.98 for u, v, s in got):
                got.append((x, y, q))
        for x, y, q in got:
            lump(c, x, y, q, rnd)
        hung(c, (0, lift), 250, 110, neck=3.2, line=HOT)
        if c is a:
            near = sorted(got, key=lambda p: math.hypot(p[0], p[1] - mid[1]) - p[2])[:4]
            angles = [math.degrees(math.atan2(y - mid[1], x)) for x, y, q in near]
        else:
            angles = [200, 222, 244, 270, 296, 318, 340]
        for t in angles:
            u, v = math.cos(math.radians(t)), math.sin(math.radians(t))
            c.arrow((mid[0] + (r - 0.9) * u, mid[1] + (r - 0.9) * v), (mid[0] + (r + 0.75) * u, mid[1] + (r + 0.75) * v), color=HOT, width=1.8)
    cross(a, (-7.8, 11.6), 0.8)
    good(b, (-7.8, 11.6), 0.8)
    a.text((7.6, 2.8), "air", pos="right", gap=0, size="small")
    b.text((7.6, 2.8), "water", pos="right", gap=0, size="small", color=COLD)
