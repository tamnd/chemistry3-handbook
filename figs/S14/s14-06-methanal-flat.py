"""S14, Chapter 6, fig:shp-methanal-flat. Methanal from the front and from its edge."""

import math

import numpy as np
from _s14 import page
from _s14_06 import ANGLE, SHARED, band, mol, near, shape

from chb.figlib import WIDE, domains, figure

M = mol("formaldehyde")
A = math.radians(ANGLE["H2CO"] / 2)
WAY = np.array([(0, 1, 0), (-math.sin(A), -math.cos(A), 0), (math.sin(A), -math.cos(A), 0)])


@figure("s14-06-methanal-flat", size=(WIDE, 1.75), kind="molecule-3d",
        alt="Left, methanal from the front: C with a double bond to O upward, in a pale band, and two H below with 116 degrees between them. "
            "Right, the same molecule from its edge: all four atoms stand on one line, so it is flat.")
def methanal(c):
    page(c, WIDE, 1.75)
    near(c, M, (3, 1, 4), ANGLE["H2CO"])
    side = domains.angle(M, 2, 1, 3)
    assert abs(2 * side + ANGLE["H2CO"] - 360) < 0.1 and side > 120
    band(c, (3.0, 2.4), (3.0, 3.6), r=0.36, colour=SHARED)
    shape(c, 3, places=WAY, turn=0, tilt=0, at=(3.0, 2.3), centre="C", ends=["O", "H", "H"], orders=[2, 1, 1], bond=1.4, scale=1.0,
          marks=[(2, 3, r"116^\circ", 0.7)])
    c.text((3.5, 3.1), "the fat group", pos="right", size="footnotesize", color="mutedtext")
    c.text((3.0, 0.35), "from the front", size="small")
    shape(c, 3, places=WAY, turn=84, tilt=0, at=(8.3, 2.3), centre="C", ends=["O", "H", "H"], orders=[1, 1, 1], bond=1.4, scale=1.0)
    c.text((8.3, 0.35), "from the edge", size="small")
    c.arrow((5.5, 2.3), (6.4, 2.3), width=1.4)
    c.text((5.95, 2.6), "turn", size="footnotesize")
