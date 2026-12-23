"""S14, Chapter 9, fig:gec-check-order-three. Silane, methane and germane: one shape, three sizes."""

import math

from _s14 import page
from _s14_06 import built

from chb.figlib import WIDE, figure

# The lengths of the bonds in angstroms.
THREE = (("Si", 1.48, "SiH$_4$"), ("C", 1.09, "CH$_4$"), ("Ge", 1.53, "GeH$_4$"))
FOUR = [(0, 1, 0)] + [(math.sqrt(8) / 3 * math.sin(math.radians(a)), -1 / 3, math.sqrt(8) / 3 * math.cos(math.radians(a))) for a in (100, 220, 340)]


@figure("s14-09-check-order-three", size=(WIDE, 1.65), kind="molecule-3d",
        alt="Three models of molecules with the shape of a tetrahedron, silane, methane and germane. Each has one atom in the middle and four hydrogen atoms around it. "
            "Methane is the smallest of the three.")
def three(c):
    page(c, WIDE, 1.65)
    for k, (centre, long, words) in enumerate(THREE):
        x = 1.9 + 3.5 * k
        built(c, [(centre, (0, 0, 0))] + [("H", tuple(long * u for u in p)) for p in FOUR], [(0, i, 1) for i in range(1, 5)], turn=0, tilt=8, scale=0.85, at=(x, 2.15))
        c.text((x, 0.45), words)
