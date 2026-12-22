"""P1, Chapter 11, fig:sha-peroxide-twist. Hydrogen peroxide from the side and along the bond between the two O."""

import numpy as np

from chb.figlib import WIDE, domains, figure, models, molecules

H2O2 = molecules.structure("structures/hydrogen-peroxide.yaml")
XYZ = np.array(models.mo.solid(H2O2)[1])
assert round(domains.angle(H2O2, 3, 1, 2), 1) == 100.0
_a, _b = XYZ[2][1:] - XYZ[0][1:], XYZ[3][1:] - XYZ[1][1:]
TWIST = float(np.degrees(np.arccos(_a @ _b / np.linalg.norm(_a) / np.linalg.norm(_b))))
assert round(TWIST, 1) == 113.7


@figure("p1-11-peroxide-twist", size=(WIDE, 2.0), panels=2, share=False, kind="molecule-3d",
        alt="Hydrogen peroxide twice. From the side: two O joined by a bond, and on each an H, with an angle of 100 degrees. "
            "Along the bond between the two O: one O hides the other, and the two bonds to H make an angle of 113.7 degrees.")
def peroxide_twist(a, b):
    domains.molecule(a, H2O2, turn=20, tilt=-10, scale=1.1, lobes=(), angles=[(3, 1, 2, r"100.0^\circ", 0.7)])
    a.caption = "from the side"
    domains.molecule(b, H2O2, turn=90, tilt=0, scale=1.1, lobes=())
    b.text((0, 0.95), f"twist {TWIST:.1f}°", pos="above", gap=1)
    b.caption = "along the bond O-O"
