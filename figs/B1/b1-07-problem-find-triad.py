"""B1, Chapter 7, fig:enz-problem-find-triad. A map of an invented pocket with one square for 1 Å."""

import math

from _b1 import MINUS, PLUS, POLAR, STRUT, page
from _b1_07 import bond, graph
from chb.figlib import FULL, figure

W = 0.95 * FULL
ATOMS = {"Ser 41": [("O", 2.0, 3.0)], "Asp 130": [("O", 9.2, 5.2)], "Ser 12": [("O", 3.0, 8.0)], "Lys 101": [("N", 5.9, 8.5)], "Asp 75": [("O", 10.5, 1.0)],
         "His 88": [("N", 4.7, 3.4), ("N", 6.7, 4.2)]}
COLOUR = {"Ser": POLAR, "His": POLAR, "Asp": MINUS, "Lys": PLUS}
SIDE = {"Ser 41": "below", "Asp 130": "above", "Ser 12": "above", "Lys 101": "above", "Asp 75": "above"}
assert round(math.dist((2.0, 3.0), (4.7, 3.4)), 1) == round(math.dist((6.7, 4.2), (9.2, 5.2)), 1) == 2.7
assert round(math.dist((3.0, 8.0), (5.9, 8.5)), 1) == 2.9


@figure("b1-07-problem-find-triad", size=(W, 3.45), kind="graph",
        alt="A map with a grid, 0 to 12 ångström to the right and 0 to 10 up. O of Ser 41 at 2.0 and 3.0. Two N of the ring of His 88 at 4.7 and 3.4 and at 6.7 and 4.2. "
            "O of Asp 130 at 9.2 and 5.2. O of Ser 12 at 3.0 and 8.0. N of Lys 101 at 5.9 and 8.5. O of Asp 75 at 10.5 and 1.0.")
def draw(c):
    page(c, W, 3.45)
    s = 0.72                                               # cm for 1 Å
    at = graph(c, 1.9, 1.15, 12 * s, 10 * s, (0, 12), (0, 10), range(0, 13), range(0, 11), "Å", "Å")
    # the ring: both N are corners 1 and 3 of a regular ring of five
    a, b = (4.7, 3.4), (6.7, 4.2)
    r = math.dist(a, b) / 2 / math.sin(math.radians(72))
    m = ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2)
    u = ((b[0] - a[0]) / math.dist(a, b), (b[1] - a[1]) / math.dist(a, b))
    n = (-u[1], u[0])
    o = (m[0] + r * math.cos(math.radians(72)) * n[0], m[1] + r * math.cos(math.radians(72)) * n[1])
    t = math.degrees(math.atan2(a[1] - o[1], a[0] - o[0]))
    ring = [(o[0] + r * math.cos(math.radians(t + 72 * k)), o[1] + r * math.sin(math.radians(t + 72 * k))) for k in range(5)]
    assert math.dist(ring[2], b) < 1e-9
    p = [at(*q) for q in ring]
    for k in range(5):
        q = (k + 1) % 5
        bond(c, p[k], p[q], 2 if k in (1, 3) else 1, (0.24 if k in (0, 2) else 0, 0.24 if q in (0, 2) else 0), POLAR, side=1)
    for name, atoms in ATOMS.items():
        colour = COLOUR[name[:3]]
        for word, *q in atoms:
            c.circle(at(*q), 0.21, fill="white", color=colour, width=1.1)
            c.label(at(*q), rf"\mathrm{{{word}}}", pos="center", color=colour)
        if name in SIDE:
            c.text(at(*atoms[0][1:]), STRUT + name, pos=SIDE[name], color=colour, gap=8)
    c.text(at(o[0] + 1.75 * r * n[0], o[1] + 1.75 * r * n[1]), STRUT + "His 88", color=POLAR)
