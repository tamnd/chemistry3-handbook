"""B1, Chapter 7, fig:enz-closes. Three moments of a pocket: open with water, the substrate in it, closed. Drawn, not to scale."""

import math

from _b1 import PROTEIN, STRUT, WATER, page, tint
from _b1_07 import star
from chb.figlib import FULL, figure

HINGE = (-1.55, 0.0)
WET = [(-0.75, 0.12), (-0.35, -0.22), (-0.1, 0.3), (0.3, -0.05), (0.55, 0.42), (0.7, -0.4), (1.05, 0.05), (1.4, 0.5), (1.5, -0.35), (0.15, -0.5), (1.85, 0.05)]
LEFT_OVER = [(1.35, 0.62), (1.55, -0.6), (1.75, 0.1), (-0.95, 0.0)]
OUT = [(2.05, 0.5), (2.15, -0.4)]


def half(sign, angle):
    """The upper (1) or the lower (-1) half: an outline with a hollow for the substrate, turned by the angle about the hinge."""
    pts = [(-1.55, 0.03)]
    pts += [(-0.95, 0.03)]
    pts += [(0.15 - 1.1 * math.cos(math.pi * i / 24), 0.03 + 0.4 * math.sin(math.pi * i / 24)) for i in range(25)]
    pts += [(1.6, 0.03)]
    pts += [(0.0 + 1.72 * math.cos(math.pi * i / 40), 0.12 + 1.45 * math.sin(math.pi * i / 40) ** 0.8) for i in range(2, 39)]
    return [turn(p, sign, angle) for p in pts]


def turn(p, sign, angle):
    a = math.radians(angle)
    u, v = p[0] - HINGE[0], p[1] - HINGE[1]
    return HINGE[0] + u * math.cos(a) - v * math.sin(a), sign * (HINGE[1] + u * math.sin(a) + v * math.cos(a))


@figure("b1-07-pocket-closes", size=(FULL, 2.0), kind="structure",
        alt="Three moments. First an enzyme of two halves stands open like a mouth, full of small blue dots of water, with a star on each half far from the "
            "other. Then two joined rings lie in the open mouth, and most of the water is gone. In the third drawing the halves are closed around the "
            "rings, and the two stars stand at the link between the rings.")
def draw(c):
    page(c, FULL, 2.0)
    for k, (angle, words) in enumerate(((19, "open, full of water"), (19, "the substrate is in"), (0, "closed"))):
        x, y = 2.2 + 4.45 * k, 2.85
        for s in (1, -1):
            c.polygon([(x + a, y + b) for a, b in half(s, angle)], fill=tint(PROTEIN, 0.72), color=PROTEIN, width=1.0)
        if k:
            for s in (-1, 1):
                m = (0.15 + 0.5 * s, 0.0)
                c.polygon([(x + m[0] + 0.33 * math.cos(math.radians(60 * i)), y + m[1] + 0.33 * math.sin(math.radians(60 * i))) for i in range(6)],
                          fill="white", color="ink", width=1.3)
            c.segment((x - 0.02, y), (x + 0.32, y), color="accent", width=2.4)
        for a, b in (WET if k == 0 else LEFT_OVER if k == 1 else OUT):
            c.circle((x + a, y + b), 0.09, n=24, fill=WATER, color=None)
        for s in (1, -1):
            a, b = turn((0.15, 0.36), s, angle)
            star(c, x + a, y + b, 0.17)
        c.text((x, 0.45), STRUT + words)
    for x in (4.42, 8.87):
        c.arrow((x - 0.18, 4.4), (x + 0.3, 4.4), color="ink", width=1.2)
