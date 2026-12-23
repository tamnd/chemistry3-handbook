"""S2, Chapter 7, fig:rai-box-and-sky. The box beside the sea and a cloud, with the same arrows."""

import numpy as np
from _s2 import CM, SKY, TABLE, WATER, WATER_EDGE, Art, away, box, ground, page
from _s2_07 import JOINED, big_cloud, down, rain, rainbox
from _s2_steam import tag
from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s2-07-box-and-sky", size=(FULL, 3.0), kind="drawing",
        alt="Two pictures side by side. Left: a box with water. A dashed arrow goes up to the lid, which is marked cool, and a drop falls from the lid. "
            "Right: the sea under a cloud. A dashed arrow goes up from the sea to the cloud, the air up there is marked cold, and rain falls from the "
            "cloud into the sea.")
def box_and_sky(c):
    page(c, FULL, 3.0)
    h = CM * 3.0 - 0.05
    for x0, x1 in ((0.05, 6.55), (6.91, 13.41)):
        ground(c, x0, 0.05, x1, h, wall="#FFF6E3" if x0 < 1 else SKY)
    Art(c).shape(np.array([(x, min(y, 1.0)) for x, y in box(0.05, 0.05, 6.55, h, 0.3)]), TABLE, None)
    a = Art(c, (3.3, 0.7), 1.55)
    rainbox(a, "cool", JOINED, [(0.8, 1.25, 0.16)])
    away(Art(c), (2.1, 1.9), h=1.35)
    Art(c).shape(np.array([(x, min(y, 1.75)) for x, y in box(6.91, 0.05, 13.41, h, 0.3)]), WATER, None)
    for x, y in ((7.4, 1.2), (9.3, 0.7), (11.4, 1.15), (12.2, 0.55)):
        Art(c).stroke([(x, y), (x + 0.25, y + 0.12), (x + 0.5, y), (x + 0.75, y + 0.12), (x + 1.0, y)], "#FFFFFF", 1.8)
    Art(c).stroke([(6.93, 1.75), (13.39, 1.75)], WATER_EDGE, 1.6, soft=False)
    big_cloud(Art(c, (10.4, 5.15), 0.9))
    rain(Art(c), 10.4, 12.6, 2.1, 4.6, 0.12)
    away(Art(c), (8.6, 1.95), h=2.35)
    for p, word, x0 in (((3.3, 6.0), "cool", 3.3), ((10.4, 7.0), "cold", 10.4)):
        tag(Art(c), p, word)
    down(c, (3.3, 5.6), (3.3, 4.25))
    for x0, x1 in ((0.05, 6.55), (6.91, 13.41)):
        c.path(box(x0, 0.05, x1, h, 0.3), closed=True, color="#C9B99C", width=1.0)
