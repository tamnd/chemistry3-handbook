"""F1, Chapter 8, fig:vec-prob-dipoles. Three molecules C2H2Cl2 with ideal angles, without their arrows."""

import math

from _f1_08 import atom

from chb.figlib import FULL, figure


def ray(angle, r):
    t = math.radians(angle)
    return r * math.cos(t), r * math.sin(t)


# the directions of Cl and H at the left and at the right carbon
CASES = ((("Cl", "Cl"), ("H", "H")), (("Cl", "H"), ("Cl", "H")), (("Cl", "H"), ("H", "Cl")))


def total(case):
    """The length of the sum when each C-Cl is an arrow of 1.45 D that points from the Cl to the C."""
    x = y = 0.0
    for names, ways in zip(case, ((120, 240), (60, 300)), strict=True):
        for name, way in zip(names, ways, strict=True):
            if name == "Cl":
                x, y = x - ray(way, 1.45)[0], y - ray(way, 1.45)[1]
    return math.hypot(x, y)


assert [f"{total(case):.2f}" for case in CASES] == ["1.45", "2.51", "0.00"]


@figure("f1-08-prob-dipoles", size=(FULL, 1.9), panels=3, kind="drawing",
        alt="Three flat molecules with two carbon atoms and a double bond. In the first both Cl are at the left carbon. In the second there is one "
            "Cl at each carbon, both above. In the third there is one Cl at each carbon, one above and one below.")
def prob_dipoles(*panels):
    for c, case in zip(panels, CASES, strict=True):
        c.fixed = 1.0
        for up in (0.07, -0.07):
            c.segment((-0.55, up), (0.55, up), color="ink", width=1.6)
        for x, names, ways in zip((-0.55, 0.55), case, ((120, 240), (60, 300)), strict=True):
            for name, way in zip(names, ways, strict=True):
                q = ray(way, 1.2)
                c.segment((x, 0), (x + q[0], q[1]), color="ink", width=1.6)
                atom(c, (x + q[0], q[1]), name, 0.27 if name == "Cl" else 0.22)
            atom(c, (x, 0), "C", 0.24)
        c.view(-1.7, 1.7, -1.4, 1.4)
