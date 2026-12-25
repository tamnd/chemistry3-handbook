"""O3, Chapter 8, fig:kie-bent. A pass on a straight line and a pass around a corner."""

import math

import numpy as np
from _o3_08 import FULL, LIGHT, atom, bond, figure, frame, lines, page, say
@figure("o3-08-bent-road-smaller-effect", size=(FULL, 2.2), aspect="auto", kind="structure",
        alt="On the left carbon, hydrogen and a base stand on one straight line, with dashed bonds on both sides of the hydrogen atom. On the right "
            "two carbon atoms are joined, and the hydrogen atom stands over the bond between them with a dashed bond to each.")
def bent_road(c):
    page(c, FULL, 2.2)
    for x, t in ((0.1, "a straight way"), (6.85, "a bent way")):
        frame(c, x, 0.2, x + 6.5, 4.9)
        say(c, x + 3.25, 5.25, t)
    C, h, b = (2.0, 2.9), (3.5, 2.9), (5.0, 2.9)
    atom(c, C, "C")
    atom(c, h, "H", LIGHT)
    atom(c, b, "B")
    bond(c, C, h, "half", 0.22, 0.24)
    bond(c, h, b, "half", 0.24, 0.24)
    bond(c, C, (1.1, 3.55), a=0.22, b=0)
    bond(c, C, (0.95, 2.6), "front", a=0.22, b=0)
    bond(c, C, (1.35, 2.0), "back", a=0.22, b=0)
    c.arrow((2.95, 3.55), (4.05, 3.55), color="accent", width=1.0)
    lines(c, 3.35, 1.35, ["The stretch is gone on the pass:", "up to about 7"], "mutedtext")
    a, b, h = (9.2, 2.35), (11.1, 2.35), (10.15, 3.75)
    atom(c, a, "C")
    atom(c, b, "C")
    atom(c, h, "H", LIGHT)
    bond(c, a, b, a=0.22, b=0.22)
    bond(c, a, h, "half", 0.24, 0.24)
    bond(c, h, b, "half", 0.24, 0.24)
    for p, s in ((a, -1), (b, 1)):
        bond(c, p, (p[0] + s * 0.95, p[1] + 0.35), a=0.22, b=0)
        bond(c, p, (p[0] + s * 0.8, p[1] - 0.55), "front", a=0.22, b=0)
    c.path([(10.15 + 1.0 * math.sin(t), 3.45 + 0.85 * math.cos(t)) for t in np.linspace(-1.15, 1.15, 25)], color="accent", width=1.0, arrow="->")
    lines(c, 10.1, 1.35, ["More a bend than a stretch:", "2.5 to 3.5"], "mutedtext")
