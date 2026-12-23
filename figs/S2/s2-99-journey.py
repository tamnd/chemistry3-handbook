"""S2, Back matter, fig:s2-journey. The map with four empty places for the four word cards."""

import numpy as np
from _s2 import box, page
from _s2_00 import BLUE, DEEP, WATER_EDGE, Art
from _s2_11 import flake, land, way

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s2-99-journey", size=(FULL, 3.15), kind="drawing",
        alt="The map of the way with four empty dashed boxes. The first lies beside the dashed arrow that goes up from the sea. The second lies "
            "beside the arrow into the cloud. The third lies beside the arrow from the cloud to the hill with snow. The fourth lies beside the arrow "
            "from the snow down to the river. The rain is round drops without a tip.")
def journey(c):
    page(c, FULL, 3.15)
    land(c)
    for x, y in ((4.9, 5.05), (5.6, 4.7), (6.25, 5.15), (5.35, 4.0), (6.1, 4.1)):
        Art(c).dot((x, y), 0.15, BLUE, DEEP, 1.0)
    for x, y in ((3.25, 5.75), (2.85, 5.3), (3.55, 5.2)):
        flake(Art(c, (x, y), 0.2))
    way(c, [(10.2, 2.3), (10.5, 3.6), (10.0, 5.1)], WATER_EDGE, dashed=True)
    way(c, [(9.7, 5.7), (8.6, 6.3), (7.2, 6.3)])
    way(c, [(6.9, 5.3), (6.95, 4.4), (6.75, 3.3)])
    way(c, [(3.4, 6.5), (2.5, 6.3), (2.05, 5.45)])
    way(c, [(2.5, 3.9), (3.2, 3.0), (3.6, 2.1)])
    way(c, [(4.9, 0.75), (6.6, 0.55), (8.3, 0.5)])
    a = Art(c)
    for x, y in ((11.9, 3.7), (8.6, 7.15), (1.4, 7.25), (1.55, 1.95)):
        p = np.asarray(box(x - 1.15, y - 0.42, x + 1.15, y + 0.42, 0.1))
        a.shape(p, "#FFFFFF", None, opacity=0.85)
        q = np.concatenate([p, p[:1]])
        s = np.concatenate([[0], np.cumsum(np.hypot(*np.diff(q, axis=0).T))])
        for g in np.arange(0, s[-1] - 0.1, 0.3):
            v = np.linspace(g, min(g + 0.18, s[-1]), 4)
            a.stroke(np.stack([np.interp(v, s, q[:, 0]), np.interp(v, s, q[:, 1])], axis=1), "#C2562E", 2.4, soft=False)
    c.path(box(0.05, 0.05, 13.4, 7.9, 0.3), closed=True, color="#C9B99C", width=1.0)
