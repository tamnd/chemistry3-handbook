"""F1, Chapter 8, fig:vec-ice-rings. The oxygen atoms of ice from above, along the edge c."""

import itertools

import numpy as np
from _f1_08 import EDGE_A, floor

from chb.figlib import WIDE, elements, figure, tint

K = 0.52


@figure("f1-08-ice-rings", size=(WIDE, 3.0), kind="crystal",
        alt="A net of rings with six oxygen atoms each, seen from above. The middle of each ring is empty. A leaning four-sided box "
            "with the edge 4.506 angstrom and the angle 120 degrees marks the floor of one cell. A dot in a ring marks a channel.")
def ice_rings(c):
    c.fixed = 1.0
    sites = [K * floor(i + x, j + y) for i, j in itertools.product(range(-2, 5), repeat=2) for x, y in ((1 / 3, 2 / 3), (2 / 3, 1 / 3))]
    inside = [p for p in sites if -4.2 < p[0] < 5.0 and -1.6 < p[1] < 4.4]
    corners = [K * floor(*p) for p in ((0, 0), (1, 0), (1, 1), (0, 1))]
    c.polygon([tuple(p) for p in corners], fill=tint("#0F6868", 0.82), color="#0F6868", width=1.4)
    near = K * EDGE_A / 3 ** 0.5
    for p, q in itertools.combinations(inside, 2):
        if abs(np.linalg.norm(p - q) - near) < 0.01:
            c.segment(tuple(p), tuple(q), color="muted", width=1.6)
    for p in inside:
        elements.atom(c, tuple(p), "O", 0.2, "symbol")
    c.label(tuple(0.8 * corners[0] + 0.2 * corners[1]), "a", pos="below", gap=4, color="#0F6868")
    c.label(tuple(0.25 * corners[0] + 0.75 * corners[3]), "b", pos="left", gap=4, color="#0F6868")
    c.text(tuple(corners[0] - corners[1]), "channel", pos="center", gap=0, color="ink")
