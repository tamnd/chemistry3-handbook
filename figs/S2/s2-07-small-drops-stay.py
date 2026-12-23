"""S2, Chapter 7, fig:rai-small-drops-stay. A cloud with a lens over it that shows its tiny drops, and large drops that fall."""

import numpy as np
from _s2 import CM, GRASS, Art, box, lens, page, yard
from _s2_07 import big_cloud, fall, rain
from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s2-07-small-drops-stay", size=(FULL, 3.0), kind="drawing",
        alt="A cloud in the sky. A round lens over its left part shows many tiny round drops with air between them. Under the right part of the cloud "
            "large drops fall to a meadow.")
def small_drops_stay(c):
    page(c, FULL, 3.0)
    h = CM * 3.0 - 0.05
    yard(c, (0.05, 0.05, 13.41, h), 1.0)
    Art(c).shape(np.array([(x, min(y, 1.0)) for x, y in box(0.05, 0.05, 13.41, h, 0.3)]), GRASS, None)
    big_cloud(Art(c, (7.4, 4.85), 1.35))
    rain(Art(c), 7.4, 10.6, 1.2, 3.75, 0.17)
    p, r = (4.3, 4.5), 1.75
    Art(c).dot(p, r, "#FFFFFF")
    a = Art(c)
    for i in range(-4, 5):
        for j in range(-4, 5):
            x, y = 0.42 * i + 0.21 * (j % 2) + 0.06 * ((3 * i + j) % 3 - 1), 0.4 * j + 0.05 * ((i + 2 * j) % 3 - 1)
            if x * x + y * y < (r - 0.2) ** 2:
                fall(a, p[0] + x, p[1] + y, 0.085)
    lens(c, p, r, handle=-125)
    c.path(box(0.05, 0.05, 13.41, h, 0.3), closed=True, color="#C9B99C", width=1.0)
