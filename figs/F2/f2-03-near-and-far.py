"""F2, Chapter 3, fig:eha-near-and-far. The air over a puddle of acetone and the mean of the whole room.

Vapour pressure of acetone at 20 degrees: 24 kPa of 101 kPa, so 24 of 100 molecules. In the room 55 of a million, one of 18 000.
"""

import random

from _f2_03 import LIQUID, STEEL, goggles, head, place, spline

from chb.figlib import FULL, figure, tint

assert round(100 * 24.4 / 101.3) == 24 and round(1e6 / 55, -3) == 18000


def spread(n, w, h, gap, seed, bad):
    rng, out = random.Random(seed), []
    for _ in range(60000):
        p = (rng.uniform(0.1, w - 0.1), rng.uniform(0.1, h - 0.1))
        if len(out) < n and not bad(*p) and all((p[0] - q[0]) ** 2 + (p[1] - q[1]) ** 2 > gap * gap for q in out):
            out.append(p)
    assert len(out) == n
    return out


@figure("f2-03-near-and-far", size=(FULL, 2.3), kind="particles",
        alt="Left: a wet puddle on a bench, a face with goggles close over it, and 100 dots of air between them; 24 of the dots are coloured. A label says 24 of 100. "
            "Right: a whole room with a bench and a person in it, drawn small, with 100 pale dots and no coloured one. A label says 1 of 18 000.")
def near(c):
    c.view(0, 13.4, 0, 5.8)
    air = tint(STEEL, 0.6)
    # near: the puddle and the nose
    c.polygon([(0.1, 0.55), (6.2, 0.55), (6.2, 0.9), (0.1, 0.9)], fill=tint(STEEL, 0.45), width=0.8)
    c.polygon(spline([(0.6, 0.9), (1.3, 1.08), (3.2, 1.12), (5.0, 1.06), (5.7, 0.9)], 8), fill=tint(LIQUID, 0.5), color=LIQUID, width=0.8)
    dots = spread(100, 5.9, 1.75, 0.235, 4, lambda x, y: x < 0.1)
    # the nearer to the liquid, the more vapour; the count over the liquid is what the vapour pressure says
    rich = set(sorted(range(100), key=lambda i: (i * 37) % 100)[:24])
    for i, (x, y) in enumerate(dots):
        c.circle((0.25 + x, 1.18 + y), 0.075, fill=LIQUID if i in rich else air, color=None)
    at = (2.2, 4.15)
    head(c, at, 1.05)
    goggles(c, at, 1.05)
    c.text((6.2, 4.6), "24 of 100", pos="left", gap=0, color=LIQUID)
    c.text((6.2, 4.05), "molecules here", pos="left", gap=0)
    c.text((3.15, 0.5), "over the wet puddle", pos="below", gap=3)
    # far: the room
    x0, x1, y0, y1 = 7.3, 13.2, 0.55, 4.25
    c.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], fill="white", width=1.2)
    for x, y in spread(100, x1 - x0, y1 - y0, 0.33, 9, lambda u, v: 2.7 < u < 5.0 and v < 1.35 or 1.3 < u < 2.6 and v < 2.5):
        c.circle((x0 + x, y0 + y), 0.075, fill=air, color=None)
    c.polygon([(x0 + 2.8, y0 + 1.05), (x0 + 4.9, y0 + 1.05), (x0 + 4.9, y0 + 1.2), (x0 + 2.8, y0 + 1.2)], fill=tint(STEEL, 0.45), width=0.8)
    for u in (3.0, 4.7):
        c.segment((x0 + u, y0), (x0 + u, y0 + 1.05), width=1.0)
    c.circle((x0 + 1.95, y0 + 2.15), 0.24, fill="white", width=0.9)
    c.polygon(place(spline([(-0.3, 0), (-0.36, 1.0), (-0.36, 1.6), (-0.12, 1.82), (0.12, 1.82), (0.36, 1.6), (0.36, 1.0), (0.3, 0)], 5), (x0 + 1.95, y0)), fill="white", width=0.9)
    c.text((x1, 5.35), "1 of 18 000", pos="left", gap=0, color=LIQUID)
    c.text((x1, 4.75), "molecules, when all is mixed", pos="left", gap=0)
    c.text(((x0 + x1) / 2, 0.5), "in the whole room", pos="below", gap=3)
