"""S14, Chapter 6, fig:shp-turn-and-name. One molecule from three sides."""

import math

import numpy as np
from _s14 import page
from _s14_06 import CORNERS, shape

from chb.figlib import WIDE, figure

K = 1 / math.sqrt(2)
WAY = np.array(CORNERS) / math.sqrt(3) @ np.array([(K, -K, 0), (K, K, 0), (0, 0, 1)]).T      # seen from the front: a plus sign


@figure("s14-06-turn-and-name", size=(WIDE, 1.45), kind="molecule-3d",
        alt="A grey molecule with four outer balls from three sides. From the first side it looks like a flat cross. In the two other views "
            "the balls stand in front of the middle and behind it.")
def turned(c):
    page(c, WIDE, 1.45)
    for x, turn, tilt, t in ((1.8, 0, 0, "from the front"), (5.4, 30, 14, "turned a little"), (9.0, 54, 24, "turned more")):
        shape(c, 4, places=WAY, turn=turn, tilt=tilt, scale=0.8, bond=1.4, at=(x, 2.15), grey=True)
        c.text((x, 0.3), t, size="small")
    for x in (3.6, 7.2):
        c.arrow((x - 0.22, 2.15), (x + 0.22, 2.15), width=1.4)
