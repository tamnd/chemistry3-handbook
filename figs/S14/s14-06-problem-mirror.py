"""S14, Chapter 6, fig:shp-problem-mirror. A tetrahedron with four marks and its image in a mirror."""

import numpy as np
from _s14 import page
from _s14_06 import shape

from chb.figlib import WIDE, domains, figure, tint

WAY = domains.directions(4)[0]
IMAGE = WAY * np.array([-1, 1, 1])
assert np.linalg.det(WAY[1:]) * np.linalg.det(IMAGE[1:]) < 0


@figure("s14-06-problem-mirror", size=(WIDE, 1.8), kind="molecule-3d",
        alt="Left, a middle ball with four white balls with the marks 1 to 4, 1 on top. In the middle stands a mirror. Right, its image: 1 on top "
            "again, and the marks 3 and 4 stand on exchanged sides.")
def mirror(c):
    page(c, WIDE, 1.8)
    marks = ["1", "2", "3", "4"]
    shape(c, 4, places=WAY, turn=24, tilt=12, scale=1.0, at=(2.5, 2.3), centre="", ends=marks, bond=1.4)
    shape(c, 4, places=IMAGE, turn=-24, tilt=12, scale=1.0, at=(8.3, 2.3), centre="", ends=marks, bond=1.4)
    c.polygon([(5.2, 0.75), (5.6, 1.15), (5.6, 4.3), (5.2, 3.9)], fill=tint("#3F7CAC", 0.75), color="ink", width=0.9)
    c.text((5.4, 0.35), "mirror", size="small")
    c.text((2.5, 0.35), "a tetrahedron", size="small")
    c.text((8.3, 0.35), "its image", size="small")
