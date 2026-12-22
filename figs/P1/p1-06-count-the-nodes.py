"""P1, Chapter 6, fig:orb-count-the-nodes. Slices through orbitals with n = 1 to 3; one more step in n, one more node."""

import math

from _p1_06 import A0, SHADE, page, speckle
from _p1_06d import MINUS, NODES, PLUS, RING, slice_dots

from chb.figlib import FULL, figure

EDGE = {1: 210, 2: 640, 3: 1300}          # pm that fit into the half width of a picture, by n


@figure("p1-06-count-the-nodes", size=(FULL, 3.35), kind="orbital",
        alt="Six slices through clouds in a table. The columns are n = 1, 2 and 3, the rows s, p and d. Nodes are dashed: "
            "none in 1s, one circle in 2s, two circles in 3s, one straight line in 2p, a line and a circle in 3p, two crossed "
            "lines in 3d. Under the columns: 0, 1 and 2 nodes.")
def count_nodes(c):
    page(c, 13.46, 8.5)
    half = 1.12
    for n in (1, 2, 3):
        x = 2.6 + 4.1 * (n - 1)
        c.label((x, 8.2), f"n = {n}", pos="center", gap=0)
        for l in range(n):
            y, s = 6.75 - 2.5 * l, half / EDGE[n]
            m = {0: 0, 1: 0, 2: -1}[l]
            dots = [p for p in slice_dots(n, l, m, 900) if math.hypot(p[0], p[1]) < EDGE[n]]
            for sign, colour in ((1, PLUS), (-1, MINUS)):
                speckle(c, ((x + s * a, y + s * b) for a, b, q in dots if q == sign), colour=colour, size=0.9)
            for r in NODES.get((n, l), ()):
                c.circle((x, y), s * r, color=RING, width=0.9, dash="dashed", layer=3)
            for a in {0: (), 1: (0,), 2: (0, 90)}[l]:
                u, v = half * math.cos(math.radians(a)), half * math.sin(math.radians(a))
                c.segment((x - u, y - v), (x + u, y + v), color=RING, width=0.9, dash="dashed", layer=3)
            assert len(NODES.get((n, l), ())) + l == n - 1
            c.text((x + 1.2, y + 0.8), f"{n}{'spd'[l]}", pos="right", gap=0)
        c.text((x, 0.3), ("no node", "1 node", "2 nodes")[n - 1], pos="center", gap=0, color=RING)
    for l in range(3):
        c.label((0.25, 6.75 - 2.5 * l), f"\\ell = {l}", pos="right", gap=0, color=SHADE)
    assert abs(A0 - 52.918) < 1e-3
