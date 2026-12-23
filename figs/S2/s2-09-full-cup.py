"""S2, Chapter 9, fig:drp-full-cup. A cup of clear plastic that is more than full: the water stands higher than the edge."""

import numpy as np
from _s2 import CM, TABLE, WATER, WATER_EDGE, Art, box, ground, page
from _s2_09 import ball, dome, pipette, reach

from chb.figlib import FULL, MAIN, figure

COLOURS = "real"


@figure("s2-09-full-cup", size=(FULL, 2.8), kind="drawing",
        alt="A clear cup from the side, full of water. The top of the water is a flat hill and stands a little higher than the edge of the cup. Over it Grandfather's hand holds a pipette, and a round drop falls.")
def full_cup(c):
    page(c, FULL, 2.8)
    ground(c, 0.05, 0.05, 13.41, CM * 2.8 - 0.05, floor=1.2, under=TABLE)
    a = Art(c, (5.6, 0.6), 0.88)
    a.shape(np.array([(-1.75, 0.0), (1.75, 0.0), (2.2, 3.5), (-2.2, 3.5)]), "#FCEBAE", None)
    a.shape(np.array([(-1.65, 0.1), (1.65, 0.1), (2.13, 3.5), *[(-x, 3.5 + y) for x, y in dome(4.26, 0.36)], (-2.13, 3.5)]), WATER, None)
    a.stroke([(x, 3.5 + y) for x, y in dome(4.26, 0.36)], WATER_EDGE, 2.4, soft=False)
    a.stroke([(-2.2, 3.5), (-1.75, 0.0), (1.75, 0.0), (2.2, 3.5)], "#8A6A1E", 2.6, soft=False)
    a.stroke([(-1.55, 2.9), (-1.35, 1.2)], "#FFFFFF", 3.0, soft=False)
    p = Art(c, (6.2, 4.65), 0.6, turn=-32)
    pipette(p)
    b = Art(c)
    reach(b, "grandfather", (13.41, 5.2), p.T([(0, 2.75)])[0], 0.4, 0.75)
    ball(b, (6.12, 4.38), 0.14)
    c.path(box(0.05, 0.05, 13.41, CM * 2.8 - 0.05, 0.3), closed=True, color="#C9B99C", width=1.0, layer=MAIN)
