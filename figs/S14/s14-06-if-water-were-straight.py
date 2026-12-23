"""S14, Chapter 6, fig:shp-if-water-were-straight. The arrows of water, bent and straight."""

import numpy as np
from _s14 import page
from _s14_06 import ANGLE, bent, shape, strike, tick

from chb.figlib import WIDE, figure


@figure("s14-06-if-water-were-straight", size=(WIDE, 1.7), kind="molecule-3d",
        alt="Left, water with its angle of 104.5 degrees, an arrow beside each bond from O to H, and a thick arrow down: 1.85 D. Right, the same "
            "atoms on one line. The two arrows point away from each other and cancel: 0 D. This molecule does not exist.")
def straight(c):
    page(c, WIDE, 1.7)
    k = {"centre": "O", "ends": "H", "scale": 1.0, "bond": 1.35, "gap": 0.42, "turn": 0, "tilt": 0, "arrows": [1, 1]}
    way = bent(ANGLE["H2O"])
    whole = np.linalg.norm(way[0] + way[1])
    shape(c, 4, 2, places=way, at=(2.8, 3.1), hide=True, total=((2.8, 2.6), 0.6 * 1.85 / whole), **k)
    zero = shape(c, 2, 0, at=(8.1, 2.6), **k)
    assert np.linalg.norm(zero) < 1e-9
    c.text((2.8, 0.85), "104.5°: the sum is 1.85 D", size="small")
    tick(c, 2.8, 0.35)
    c.text((8.1, 0.85), "180°: the sum would be 0", size="small")
    strike(c, 8.1, 0.35, 0.14)
    c.segment((5.4, 0.2), (5.4, 4.1), color="light", width=0.8)
