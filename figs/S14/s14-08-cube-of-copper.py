"""S14, Chapter 8, fig:met-cube-of-copper. The cube that repeats in copper: where the atoms stand, what lies inside, and the count."""

import itertools
import math

from _s14_08 import COIN, COPPER, EDGE, FILL, STRUT, Look, ball, page

from chb.figlib import FULL, figure

R = math.sqrt(2) / 4                                               # the radius of a ball, for a cube with the edge 1
CORNERS = list(itertools.product((0, 1), repeat=3))
FACES = [tuple(0.5 if k != a else s for k in range(3)) for a in range(3) for s in (0, 1)]


def edges(c, look):
    for p, q in itertools.combinations(CORNERS, 2):
        if sum(abs(a - b) for a, b in zip(p, q, strict=True)) == 1:
            hidden = (0, 1, 0) in (p, q)
            c.segment(look(p), look(q), color="muted", width=0.7 if hidden else 1.0, dash="dashed" if hidden else "solid")


@figure("s14-08-cube-of-copper", size=(FULL, 2.2), kind="crystal",
        alt="A cube with a ball at each of the eight corners and one in the middle of each of the six faces. Beside it the same cube cut from full balls: each face shows a full circle "
            "in the middle and a quarter at each corner. On the right the count: 8 times one eighth is 1, 6 times one half is 3, together 4 atoms.")
def cube_of_copper(c):
    page(c, FULL, 2.2)
    look = Look(1.75, 1.45, 2.7, -24.0, 20.0)
    edges(c, look)
    for p, kind in sorted([(p, COPPER) for p in CORNERS] + [(p, COIN) for p in FACES], key=lambda t: look.near(t[0])):
        ball(c, look(p), 0.24, kind)
    cut = Look(6.3, 1.45, 2.7, -24.0, 20.0)
    for origin, u, v in (((0, 0, 0), (1, 0, 0), (0, 0, 1)), ((0, 0, 1), (1, 0, 0), (0, 1, 0)), ((0, 0, 0), (0, 1, 0), (0, 0, 1))):
        if origin == (0, 0, 0) and u == (0, 1, 0) and cut.near((0, 0.5, 0.5)) < cut.near((1, 0.5, 0.5)):
            origin = (1, 0, 0)

        def put(a, b, o=origin, u=u, v=v):
            return cut(tuple(o[k] + a * u[k] + b * v[k] for k in range(3)))

        c.path([put(0, 0), put(1, 0), put(1, 1), put(0, 1)], closed=True, fill="white", color="ink", width=1.0, layer=FILL)
        for (a, b), first in (((0, 0), 0), ((1, 0), 90), ((1, 1), 180), ((0, 1), 270)):
            arc = [(a + R * math.cos(math.radians(first + t)), b + R * math.sin(math.radians(first + t))) for t in range(0, 91, 6)]
            c.path([put(a, b)] + [put(*p) for p in arc], closed=True, fill=COPPER, color=EDGE[COPPER], width=0.8)
        c.path([put(0.5 + R * math.cos(math.radians(t)), 0.5 + R * math.sin(math.radians(t))) for t in range(0, 360, 6)], closed=True, fill=COIN, color=EDGE[COIN], width=0.8)
        c.path([put(0, 0), put(1, 0), put(1, 1), put(0, 1)], closed=True, color="ink", width=1.0)
    for y, colour, left, right in ((4.1, COPPER, r"8 \times \frac{1}{8}", "= 1"), (2.85, COIN, r"6 \times \frac{1}{2}", "= 3")):
        ball(c, (10.1, y), 0.24, colour)
        c.label((10.5, y), left, pos="right", gap=0)
        c.label((12.1, y), right, pos="right", gap=0)
    c.segment((9.85, 2.15), (13.0, 2.15), color="ink", width=0.8)
    c.text((10.5, 1.7), STRUT + "atoms", pos="right", gap=0)
    c.label((12.1, 1.7), "4", pos="right", gap=8)
    for x, words in ((2.4, "where the atoms stand"), (7.0, "what lies inside"), (11.4, "the count")):
        c.text((x, 0.4), STRUT + words)
