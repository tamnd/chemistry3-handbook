"""P1, Chapter 6, fig:orb-misconception-orbits. Four drawings of a hydrogen atom as learners make them, all four of them wrong
in one point: a circle, a box, a wavy line, a fog. Below each one what it gets right."""

import math

from _p1_06 import NEG, SHADE, page

from chb.figlib import BACK, FULL, figure

RED = "#C2410C"
X = (1.75, 5.07, 8.39, 11.71)
Y, R = 3.35, 1.15


@figure("p1-06-misconception-orbits", size=(FULL, 2.05), kind="graph", aspect="auto",
        alt="Four drawings of a hydrogen atom, A to D. A: an electron on a circle with an arrow. B: an electron inside a thick "
            "ball-shaped wall. C: an electron on a wavy line that closes round the nucleus. D: an even grey fog with a sharp "
            "edge and no electron. Under them: the size is right; it has room on all sides; a wave has to fit; the charge is spread for a "
            "neighbour.")
def four(c):
    page(c, 13.46, 5.2)
    for x, name in zip(X, "ABCD"):
        c.text((x - 1.45, 4.85), name, pos="center", gap=0)
    # A: the planet
    c.circle((X[0], Y), R, color="ink", width=1.0)
    c.arrow((X[0] + 0.45, Y + R + 0.2), (X[0] - 0.45, Y + R + 0.2), color=SHADE, width=0.9)
    c.circle((X[0] + R * math.cos(0.6), Y + R * math.sin(0.6)), 0.11, color=None, fill=NEG, layer=3)
    # B: the box
    c.circle((X[1], Y), R, color="#334155", width=4.0, fill="#F1F5F9", layer=BACK)
    c.circle((X[1] + 0.55, Y + 0.35), 0.11, color=None, fill=NEG, layer=3)
    # C: the wavy line, four waves in one turn
    pts = []
    for k in range(361):
        t = math.radians(k)
        r = 0.92 * R * (1 + 0.16 * math.sin(4 * t))
        pts.append((X[2] + r * math.cos(t), Y + r * math.sin(t)))
    c.path(pts, color="ink", width=1.0, closed=True)
    c.circle(pts[22], 0.11, color=None, fill=NEG, layer=3)
    # D: the fog
    c.circle((X[3], Y), R, color=None, fill="#C7D6F5", layer=BACK)
    for x in X:
        c.circle((x, Y), 0.07, color=None, fill=RED, layer=3)
    for x, one, two in zip(X, ("a planet", "a box", "a wavy path", "a fog"),
                           ("size", "all sides", "waves fit", "for neighbours")):
        c.text((x, 1.65), one, pos="center", gap=0)
    c.segment((0.3, 1.2), (13.16, 1.2), color=SHADE, width=0.5)
    for x, one, two in zip(X, ("the size of", "the electron can be", "only some waves", "a neighbour feels"),
                           ("the circle", "on every side", "fit into an atom", "the charge spread out")):
        c.text((x, 0.8), one, pos="center", gap=0, size="footnotesize")
        c.text((x, 0.4), two, pos="center", gap=0, size="footnotesize")
