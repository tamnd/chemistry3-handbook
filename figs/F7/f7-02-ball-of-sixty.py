"""F7, Chapter 2, fig:knd-ball. The cage of sixty carbon atoms with its six axes of order five, from the side and along one of them."""

import numpy as np
from _f7 import TURN, _spot, axis, mark, page
from _f7_02 import fits, half_turn, sixty

from chb.figlib import FULL, figure, tint


@figure("f7-02-ball-of-sixty", size=(FULL, 2.9), kind="molecule-3d",
        alt="Left: a cage of sixty atoms like a football, with six blue axes. Each axis ends in a five-sided sign and goes through the middles of two opposite five-sided faces. Right: the front half of the cage along one of the axes, with a five-sided face in the middle and five six-sided faces around it.")
def ball(c):
    page(c, FULL, 2.9)
    mol, xyz, ways = sixty()
    assert len(ways) == 6 and fits(xyz, -np.eye(3))
    a = np.cos(2 * np.pi / 5), np.sin(2 * np.pi / 5)
    assert fits(xyz, [[a[0], 0, a[1]], [0, 1, 0], [-a[1], 0, a[0]]])              # the upright axis has order five
    edge = min((b for b in mol.bonds), key=lambda b: np.linalg.norm(xyz[b.a] - xyz[b.b]))
    assert fits(xyz, half_turn(xyz[edge.a] + xyz[edge.b]))                       # a half turn through the middle of an edge between two six-sided faces
    for k, v in enumerate(((20, 14, 0.62, (3.6, 3.95)), (0, 90, 0.72, (10.2, 3.95)))):
        parts = []
        for b in mol.bonds:
            (p, z), (q, w) = _spot(xyz[b.a], *v), _spot(xyz[b.b], *v)
            near = (z + w) / 2 > -0.4
            if k == 1 and not near:
                continue
            parts.append(((z + w) / 2, lambda p=p, q=q, near=near: c.segment(p, q, color="ink" if near else tint("muted", 0.5), width=1.4 if near else 0.7)))
        for p in xyz:
            (q, z) = _spot(p, *v)
            if k == 0 or z > -0.4:
                parts.append((z + 0.01, lambda q=q, z=z: c.circle(q, 0.095 if z > -0.4 else 0.05, color=None, fill="#374151" if z > -0.4 else tint("muted", 0.5))))
        if k == 0:
            for w in ways:
                parts += axis(c, w, 5, *v, half=4.35, clear=0)
        for _, draw in sorted(parts, key=lambda part: part[0]):
            draw()
        if k == 1:
            mark(c, v[3], 5, 0.24)
        c.text((v[3][0], 0.35), "six axes of order five" if k == 0 else "the front half along one of them", size="footnotesize", color=TURN if k == 0 else "ink")
    c.segment((7.1, 0.2), (7.1, 7.1), color="light", width=0.7)
