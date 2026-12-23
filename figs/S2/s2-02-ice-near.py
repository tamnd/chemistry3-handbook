"""S2, Chapter 2, fig:thw-ice-near. A block of ice behind a hand lens: cracks and small bubbles."""

import math

import numpy as np
from _s2 import CM, TABLE, Art, box, ground, lens, oval, page, person
from _s2_02 import plate, reach
from _s2_ice import CRACK, ICE, ICE_LINE, TOP, block

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s2-02-ice-near", size=(FULL, 2.8), kind="drawing",
        alt=("Mai holds a hand lens before a block of ice that stands on a plate on the table. In the lens the ice is large. It has long "
             "white cracks and round bubbles of air, small ones and larger ones."))
def ice_near(c):
    page(c, FULL, 2.8)
    b = (0.05, 0.05, CM * FULL - 0.05, CM * 2.8 - 0.05)
    a = ground(c, *b)
    mai = person(c, "mai", (3.3, 0.75), 0.82, left=None, right=None, look=(1.0, -0.6), legs=False)
    ground(c, *b, floor=2.75, wall=None, under=TABLE)
    c.path(box(*b, 0.3), closed=True, color="#C9B99C", width=1.0, layer=2)
    plate(Art(c, (9.6, 1.35)), 2.9)
    block(Art(c, (9.75, 1.15), 1.75), 0.0, puddle=0)
    r, m = 1.6, (8.6, 3.0)
    q = Art(c, m, r)
    q.shape(oval((0, 0), 1.0, 1.0, n=80), ICE, None)
    q.shape([(math.cos(t), math.sin(t)) for t in np.linspace(math.radians(38), math.radians(158), 40)], TOP, None)
    for s, w in (([(-0.72, 0.3), (-0.5, 0.05), (-0.58, -0.2), (-0.3, -0.5), (-0.34, -0.75)], 3.4), ([(-0.05, 0.28), (0.12, 0.02), (0.0, -0.22), (0.18, -0.46)], 3.4),
                 ([(0.55, 0.32), (0.42, 0.06), (0.58, -0.16)], 3.0), ([(-0.5, 0.05), (-0.3, 0.0)], 2.4), ([(0.12, 0.02), (0.28, -0.05)], 2.4)):
        q.stroke(s, CRACK, w)
    for x, y, s in ((-0.78, -0.12, 0.05), (-0.2, 0.62, 0.07), (0.3, 0.55, 0.045), (0.34, 0.24, 0.08), (0.7, -0.3, 0.07), (-0.12, -0.55, 0.075), (0.42, -0.62, 0.055), (-0.34, -0.12, 0.045), (0.32, -0.28, 0.05), (-0.56, 0.52, 0.045), (0.8, 0.12, 0.045)):
        q.dot((x, y), s, "#FFFFFF", ICE_LINE, 1.0)
        q.dot((x - 0.3 * s, y + 0.3 * s), 0.3 * s, ICE, None)
    lens(c, m, r, handle=196)
    reach(mai, "mai", 1, (m[0] - 1.95 * r, m[1] - 0.55 * r))
    reach(mai, "mai", -1, (2.0, 2.2))
