"""T6, Chapter 9, section 2. In a wide pore a molecule of a gas hits others, in a narrow one it hits the wall."""

# names
import math

from _t6 import A, mol, page, rect, says, tint, words
from _t6_09 import CLAY

from chb.figlib import FULL, figure
# end

H = 2.6


def flight(c, n, x0, y0, x1, y1, seed, step):
    """The road of one molecule with straight pieces: it turns at the wall, and after each piece when step is a length."""
    s, x, y, pts, hits = seed, x0, (y0 + y1) / 2, [], 0
    a, left = 0.9, step
    pts.append((x, y))
    while len(pts) < n:
        dx, dy = math.cos(a), math.sin(a)
        wall = ((y1 if dy > 0 else y0) - y) / dy if abs(dy) > 1e-6 else 99
        way = min(wall, left)
        x, y = x + dx * way, y + dy * way
        pts.append((x, y))
        s = s * 48271 % 2147483647
        u = s / 2147483647
        if wall <= left:
            hits += 1
            a = (-1 if dy > 0 else 1) * math.radians(38 + 74 * u if u < 0.5 else 106 + 30 * u)
            left = step
        else:
            a, left = 2 * math.pi * u, step
    return pts, hits


@figure("t6-09-wall-or-neighbour", size=(FULL, H), kind="particles",
        alt="Two pores with a molecule and its zigzag road in each. In the wide pore, 1 micrometre, there are many molecules, and the road turns where it meets another molecule. In the narrow pore, 10 nanometres, there is hardly another molecule, and the road turns at the walls.")
def way(c):
    page(c, FULL, H)
    for x0, title, sub in ((0.3, "a wide pore, 1 µm", "it hits its neighbours"), (6.95, "a narrow pore, 10 nm", "it hits the wall")):
        words(c, x0 + 3.05, 6.2, title)
        words(c, x0 + 3.05, 1.15, sub)
    solid = tint(CLAY, 0.55)
    for y0, y1 in ((5.35, 5.8), (1.6, 2.05)):
        rect(c, 0.3, y0, 6.4, y1, colour=CLAY, fill=solid)
    for y0, y1 in ((4.35, 5.8), (1.6, 3.05)):
        rect(c, 6.95, y0, 13.05, y1, colour=CLAY, fill=solid)
    road = [(0.75, 2.75), (1.6, 3.5), (1.15, 4.4), (2.15, 4.75), (2.85, 4.0), (2.4, 3.0), (3.35, 2.6), (4.15, 3.3), (3.75, 4.35), (4.75, 4.8), (5.5, 4.1), (5.05, 3.1), (5.95, 2.6)]
    c.path(road, color=A, width=1.4)
    for x, y in road[1:-1]:
        mol(c, x + 0.13, y + 0.1, "B", 0.1)
    for x, y in ((1.9, 2.5), (3.2, 4.95), (0.8, 4.9), (4.5, 2.5), (5.9, 4.95), (3.35, 3.5), (0.7, 3.7), (6.0, 3.4)):
        mol(c, x, y, "B", 0.1)
    mol(c, *road[-1], "A", 0.13)
    pts, hits = flight(c, 12, 7.3, 3.15, 13.0, 4.25, 625601, 99)
    assert hits == 11 and max(p[0] for p in pts) < 12.9 and min(p[0] for p in pts) > 7.0, pts
    c.path(pts, color=A, width=1.4)
    mol(c, *pts[-1], "A", 0.13)
    says(c, 13.35, 0.4, "drawn, not to scale; the gas is at the pressure of the air")
