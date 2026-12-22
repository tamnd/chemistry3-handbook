"""P2, Chapter 7, fig:cat-peroxide-3d. The bent and twisted shape of hydrogen peroxide. The moving figure is
interactive/peroxide-3d."""

import numpy as np

from chb.figlib import WIDE, figure, models, molecules

MOL = molecules.structure("structures/hydrogen-peroxide.yaml")
XYZ = np.array([[0.7375, -0.0528, 0], [-0.7375, -0.0528, 0], [0.817, 0.422, 0.819], [-0.817, 0.422, -0.819]])   # as in the record
LONG = float(np.linalg.norm(XYZ[0] - XYZ[1]))          # angstrom
SHORT = float(np.linalg.norm(XYZ[0] - XYZ[2]))
u, v = XYZ[2][1:] - XYZ[0][1:], XYZ[3][1:] - XYZ[1][1:]
TWIST = float(np.degrees(np.arccos(u @ v / np.linalg.norm(u) / np.linalg.norm(v))))
assert round(LONG * 100, 1) == 147.5 and round(SHORT * 100) == 95 and round(TWIST) == 120, (LONG, SHORT, TWIST)


@figure("p2-07-peroxide-3d", size=(WIDE, 2.0), kind="molecule-3d",
        alt="Hydrogen peroxide as balls and sticks, from the side and along the O-O bond. The two O-H bonds point to different "
            "sides, with an angle of 120 degrees between them when one looks along the O-O bond.")
def peroxide_3d(c):
    models.molecule(c, MOL, turn=20, tilt=15, scale=1.25, at=(2.0, 0))
    models.molecule(c, MOL, turn=84, tilt=6, scale=1.25, at=(7.8, 0))
    c.text((2.0, -0.95), "from the side", pos="below")
    c.text((7.8, -0.95), r"along the $\mathrm{O{-}O}$ bond", pos="below")
