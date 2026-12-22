"""P1, Chapter 9, fig:bon-coil-that-stops. The coil of Tolman and Stewart (1916): the wire stops and its electrons run on."""

import numpy as np
from _p1_09 import COPPER, MARK, PULL, tint

from chb.figlib import FULL, figure
from chb.figlib import elements as el


@figure("p1-09-coil-that-stops", size=(FULL, 2.3), panels=2, share=False, kind="apparatus",
        alt="Left, a wheel with a coil of copper wire on its rim. Two wires lead from the coil along the axis to a meter. "
            "An arrow shows how the wheel turns. Right, a short piece of the wire at the moment when the wheel stops: "
            "the copper cores stand still, and the electrons between them still move on in the old direction, with "
            "arrows.")
def coil_that_stops(a, b):
    a.view(-2.4, 5.0, -2.2, 2.2)
    a.caption = "a coil on a wheel, joined to a meter"
    a.circle((0, 0), 1.75, fill="white", color=COPPER, width=3.4)
    a.circle((0, 0), 1.58, color=COPPER, width=1.0)
    for k in range(6):
        u = np.array([np.cos(k * np.pi / 3 + 0.5), np.sin(k * np.pi / 3 + 0.5)])
        a.segment(0.16 * u, 1.55 * u, color="muted", width=1.2)
    a.circle((0, 0), 0.16, fill="white", width=0.9)
    turn = np.linspace(2.5, 1.0, 24)
    a.path([(2.05 * np.cos(t), 2.05 * np.sin(t)) for t in turn[:-1]], color=MARK, width=1.4)
    a.arrow((2.05 * np.cos(turn[-3]), 2.05 * np.sin(turn[-3])), (2.05 * np.cos(turn[-1]), 2.05 * np.sin(turn[-1])), color=MARK, width=1.4)
    for s in (-1, 1):
        a.path([(1.62 * np.cos(0.25 * s - 0.02), 1.62 * np.sin(0.25 * s)), (0.5, 0.07 * s), (2.6, 0.07 * s), (3.1, 0.35 * s)], width=0.8)
    a.circle((3.9, 0), 0.87, fill="white", width=1.0)
    for k in range(7):
        t = np.pi * (0.25 + k / 12)
        a.segment((3.9 + 0.62 * np.cos(t), 0.62 * np.sin(t) - 0.1), (3.9 + 0.72 * np.cos(t), 0.72 * np.sin(t) - 0.1), width=0.7)
    a.arrow((3.9, -0.35), (4.15, 0.5), color=PULL, width=1.2)
    a.text((3.9, -1.2), "meter", pos="center")
    b.view(-0.9, 6.4, -1.55, 2.6)
    b.caption = "in the wire, when the wheel has stopped"
    b.polygon([(-0.6, -0.55), (6.1, -0.55), (6.1, 1.45), (-0.6, 1.45)], fill=tint(COPPER, 0.86), color=COPPER, width=0.9)
    for y in range(2):
        for x in range(6):
            el.atom(b, (x + 0.5 * y, 0.9 * y), "Cu", r=0.32, charge=1, size="scriptsize")
    for x, y in ((0.32, 0.45), (1.28, 0.42), (2.3, 0.47), (3.27, 0.44), (4.3, 0.46), (1.02, 1.28), (2.95, 1.27), (4.02, -0.4), (1.5, -0.38), (5.05, 1.22)):
        b.arrow((x, y), (x + 0.62, y), color=PULL, width=1.1)
        b.point((x, y), r=1.5, color=PULL)
    b.text((2.6, 2.05), "the electrons run on", color=PULL, pos="center")
    b.text((2.6, -1.1), "the cores stand still", pos="center")
