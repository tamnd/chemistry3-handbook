"""F7, Chapter 11, fig:oct-cube-axes. The cube with the octahedron inside, and the three kinds of its axes."""

import math

from _f7_11 import GREEN, MIRROR, TURN, cube, edges, page, paint, spot3

from chb.figlib import FULL, figure

w3, w2 = 1 / math.sqrt(3), 1 / math.sqrt(2)
KINDS = [
    ("3 through faces", TURN, [(0, 0, 1), (1, 0, 0), (0, 1, 0)], 1.0, "quarter turns"),
    ("4 through corners", GREEN, [(1, 1, 1), (1, -1, -1), (-1, 1, -1), (-1, -1, 1)], 1.0, "turns by 120°"),
    ("6 through edges", MIRROR, [(1, 1, 0), (1, -1, 0), (1, 0, 1), (1, 0, -1), (0, 1, 1), (0, 1, -1)], 1.0, "half turns")]


@figure("f7-11-cube-with-its-axes", size=(FULL, 2.35), kind="drawing",
        alt="Three equal cubes, each with an octahedron inside, whose corners lie at the middles of the faces. In the first cube three lines go through the middles of opposite faces, in the second four lines go through opposite corners, and in the third six lines go through the middles of opposite edges.")
def axes3(c):
    page(c, FULL, 2.35)
    for k, (words, color, ways, _, turns) in enumerate(KINDS):
        v = (28, 22, 1.28, (2.35 + 4.4 * k, 2.95))
        parts = cube(c, v) + edges(c, v, color="#94A3B8", width=0.8)
        for w in ways:
            for s in (1, -1):
                f = 1.3 / math.sqrt(sum(x * x for x in w)) if k == 0 else (1.2 if k == 1 else 1.22)
                (a, y), (b, z) = spot3((0, 0, 0), v), spot3(tuple(s * f * x for x in w), v)
                parts.append(((y + z) / 2, lambda a=a, b=b, color=color: c.segment(a, b, color=color, width=1.5)))
                (q, z) = spot3(tuple(s * x for x in w), v)
                parts.append((z + 0.05, lambda q=q, color=color: c.circle(q, 0.07, fill=color, color="white", width=0.6)))
        paint(parts)
        c.text((v[3][0], 5.6), words, color=color)
        c.text((v[3][0], 0.4), turns, size="small", color="mutedtext")
