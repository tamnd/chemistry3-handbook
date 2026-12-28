"""A silver ion leaves its place in silver chloride and sits between the places; beside it the little cube in which it sits."""

from _m2_defects import *

S = 0.9


@figure("m2-09-frenkel-moves-aside", size=(FULL, 2.45), aspect="auto", kind="drawing",
        alt="Left: a layer of silver and chloride ions. One silver place is a dashed ring, and an arrow leads from it to a silver ion that is squeezed in between four ions. "
            "Right: a small cube with four silver ions and four chloride ions at its corners and one more silver ion in its middle.")
def aside(c):
    page(c, FULL, 2.45)
    a = 0.09
    push = {(4, 2): (-a, -a), (5, 2): (a, -a), (4, 3): (-a, a), (5, 3): (a, a)}
    at = layer(c, 0.75, 0.95, 8, 5, S, cation="Ag+", faults={(2, 2): None}, between={(4.5, 2.5): "Ag+"}, push=push)
    c.circle(at(4.5, 2.5), 0.41 * S, color="ink", width=2.0)
    arrow(c, at(2.35, 2.2), at(4.12, 2.38), bend=0.0, width=1.8)
    words(c, 0.75 + 3.5 * S, 5.75, "one layer", colour="mutedtext")
    # the little cube: corners of an eighth of the cell, seen from the front, a little from the right and from above
    e, dx, dy = 2.35, 0.95, 0.75
    x0, y0 = 9.35, 1.35
    p = {(i, j, k): (x0 + e * i + dx * k, y0 + e * j + dy * k) for i in (0, 1) for j in (0, 1) for k in (0, 1)}
    for u in p:
        for v in p:
            if u < v and sum(abs(m - n) for m, n in zip(u, v)) == 1:
                hidden = (0, 0, 1) in (u, v)
                c.segment(p[u], p[v], color="#9CA3AF", width=0.9, dash="dashed" if hidden else "solid")
    for u in sorted(p, key=lambda w: -w[2]):
        ion(c, *p[u], "Ag+" if sum(u) % 2 == 0 else "Cl-", 0.72)
    mid = (x0 + (e + dx) / 2, y0 + (e + dy) / 2)
    ion(c, *mid, "Ag+", 0.8)
    c.circle(mid, 0.41 * 0.8, color="ink", width=2.0)
    words(c, x0 + (e + dx) / 2, 5.75, "the little cube around it", colour="mutedtext")
    note(c, 13.45, 0.2, "silver chloride, ideal; ions of the cube drawn small")
