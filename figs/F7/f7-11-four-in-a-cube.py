"""F7, Chapter 11, fig:oct-four-in-cube. Four ligands on four corners of a cube, with two of the d orbitals."""

import math

from _f7_11 import FOUR, NAME, axes, balls, cube, d_cloud, page, paint, sticks

from chb.figlib import FULL, figure


@figure("f7-11-four-in-a-cube", size=(FULL, 2.7), kind="orbital",
        alt="Two cubes, each with four balls on every other corner and the metal at the middle. In the first cube the lobes of the clover leaf xy point at the middles of upright edges. In the second one the long lobes of z squared point at the middles of the upper and the lower face. No lobe points at a ball.")
def two(c):
    page(c, FULL, 2.7)
    for k, n in enumerate(("xy", "z2")):
        v = (28, 20, 2.3, (3.4 + 6.7 * k, 3.75))
        paint(axes(c, v, 0.95, off=0.18) + cube(c, v, 1 / math.sqrt(3)) + sticks(c, v, FOUR, metal=False) + balls(c, v, FOUR, r=0.12) + d_cloud(c, v, n, 0.72))
        c.label((v[3][0], 0.35), NAME[n], pos="center")
