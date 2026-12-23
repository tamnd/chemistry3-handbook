"""P3, Chapter 10, fig:mix-opening. One bottle of sparkling water before and after the cap comes off. A drawing."""

import random

from _p3 import page
from _p3_10 import SECOND, lines, tint

from chb.figlib import FULL, figure

H = 3.5
SHAPE = ((0, 0), (1.1, 0), (1.2, 0.15), (1.2, 4.6), (1.05, 5.1), (0.55, 6.0), (0.42, 6.4), (0.42, 7.1))


def half(z):
    """Half the width of the bottle at the height z."""
    for (r0, z0), (r1, z1) in zip(SHAPE, SHAPE[1:], strict=False):
        if z1 > z0 and z0 <= z <= z1:
            return r0 + (r1 - r0) * (z - z0) / (z1 - z0)
    return 1.1


@figure("p3-10-opening-cap", size=(FULL, H), kind="drawing",
        alt="A bottle of sparkling water twice. Left the cap is closed and the water has no bubble. Right the cap is off, gas goes out of the neck, and "
            "bubbles rise everywhere in the water.")
def opening(c):
    page(c, FULL, H)
    fill = 5.4
    for k, x in enumerate((3.4, 9.6)):
        y = 0.75
        z = [i * fill / 60 for i in range(61)]
        c.path([*[(x + half(v) - 0.06, y + v) for v in z], *[(x - half(v) + 0.06, y + v) for v in z[::-1]]], closed=True, color=None, fill=tint(SECOND, 0.78))
        c.segment((x - half(fill), y + fill), (x + half(fill), y + fill), color=SECOND, width=0.9)
        c.path([*[(x + r, y + v) for r, v in SHAPE], *[(x - r, y + v) for r, v in SHAPE[::-1]]], width=1.3, closed=k == 0)
        cap = (x, y + 7.12) if k == 0 else (x + 1.75, y + 0.02)
        c.path([(cap[0] - 0.5, cap[1] - (0.35 if k == 0 else 0)), (cap[0] + 0.5, cap[1] - (0.35 if k == 0 else 0)),
                (cap[0] + 0.5, cap[1] + (0.15 if k == 0 else 0.5)), (cap[0] - 0.5, cap[1] + (0.15 if k == 0 else 0.5))], closed=True, fill="muted", width=0.9)
        if k:
            rnd = random.Random(7)
            done = []
            while len(done) < 70:
                v = 0.15 + (fill - 0.3) * rnd.random()
                r = 0.05 + 0.055 * v / fill + 0.02 * rnd.random()
                u = (half(v) - r - 0.08) * (2 * rnd.random() - 1)
                if all((u - a) ** 2 + (v - b) ** 2 > (r + s + 0.05) ** 2 for a, b, s in done):
                    done.append((u, v, r))
                    c.circle((x + u, y + v), r, color=SECOND, fill="white", width=0.6)
            for u in (-0.22, 0, 0.22):
                c.arrow((x + u, y + 7.15), (x + 2.2 * u, y + 7.85), color="muted", width=1.0)
    lines(c, (5.0, 6.0), ("cap closed:", "3 bar above"), "right")
    c.text((5.0, 3.2), "no bubble", pos="right")
    lines(c, (11.2, 6.0), ("cap off:", "the room above"), "right")
    lines(c, (11.2, 3.2), ("the same water,", "full of bubbles"), "right")
