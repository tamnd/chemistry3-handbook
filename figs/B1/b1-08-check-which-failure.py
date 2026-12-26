"""B1, Chapter 8, fig:mmk-check-failure. Invented data for three failures: an S curve, a dying enzyme, a slow start."""

import math

from _b1 import page
from _b1_08 import brake_run, dot, letter, lived, say, small
from chb.figlib import FULL, figure

A = [(s, s ** 2.7 / (1 + s ** 2.7)) for s in (0.2, 0.4, 0.6, 0.8, 1.0, 1.4, 1.8, 2.4, 3.0)]
B = [[(u, brake_run(lived(u, parts, 40.0))) for u in range(20, 201, 30)] for parts in (1.0, 2.0)]
C = [(t, t - (1 - math.exp(-t))) for t in (0.25, 0.5, 0.75, 1.0, 1.5, 2.0, 2.5, 3.0, 3.5, 4.0)]


@figure("b1-08-check-which-failure", size=(FULL, 2.1), kind="graph",
        alt="Three small graphs of dots. a, rate against substrate: the dots begin flat, rise steeply and level off. b, product against time multiplied by enzyme: open dots for one part and full dots for two parts, "
            "and the full ones rise higher. c, product against time: the dots begin flat and then follow a straight line.")
def draw(c):
    page(c, FULL, 2.1)
    y, w, h = 0.95, 3.5, 3.4
    assert A[1][1] / A[0][1] > 2 and all(q[1] > p[1] for p, q in zip(*B))
    panels = (("a", "substrate", "rate", (0, 3.2), (0, 1.05)), ("b", "time multiplied by enzyme", "product", (0, 215), (0, 74)), ("c", "time", "product", (0, 4.3), (0, 3.3)))
    for k, (name, below, side, xr, yr) in enumerate(panels):
        x = 0.75 + 4.4 * k
        at = small(c, x, y, w, h, xr, yr)
        letter(c, x, y + h + 0.32, name)
        say(c, (x + w / 2, y), below, "below", "mutedtext", gap=3)
        c.text((x - 0.1, y + h / 2), r"\rotatebox{90}{" + side + "}", pos="left", color="mutedtext", gap=2)
        if name == "b":
            for p, q in zip(*B):
                dot(c, at(*p), "ink", 0.09, fill="white")
                dot(c, at(*q), "ink", 0.095)
            say(c, at(*B[1][-1]), "2", "above", gap=4)
            say(c, at(*B[0][-1]), "1", "below", gap=4)
        else:
            for p in (A if name == "a" else C):
                dot(c, at(*p), "ink", 0.095)
