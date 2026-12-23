"""S2, Chapter 3, fig:bck-flat-top. Water in a tilted jug has a flat top. The top of a tilted block of ice leans with it."""

import numpy as np
from _s2 import CM, INK, MAIN, PEOPLE, TABLE, Art, box, ground, page, person
from _s2_03 import ice, lean
from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s2-03-flat-top", size=(FULL, 3.0), kind="drawing",
        alt="Sam holds a clear jug that leans to the side. The top of the water in it is flat. Grandfather holds a block of ice in a towel. The block leans, and "
            "its top leans with it.")
def flat_top(c):
    page(c, FULL, 3.0)
    h = CM * 3.0 - 0.05
    ground(c, 0.05, 0.05, 13.41, h)
    person(c, "sam", (2.0, -0.35), 0.86, left=None, right=(2.3, 2.75), legs=False)
    person(c, "grandfather", (11.7, -1.35), 0.8, left=(-2.2, 2.75), right=None, legs=False)
    ground(c, 0.05, 0.05, 13.41, h, floor=1.1, wall=None, under=TABLE)
    g = Art(c, (4.75, 2.0), 1.35, turn=-24)
    y = lean(g, 0.5)
    Art(c).dot((4.5, 2.05), 0.24, PEOPLE["sam"]["skin"], INK, 1.1)
    b = Art(c, (8.4, 2.2), 1.15, turn=24)
    ice(b.sub((-0.1, 0.0)), "box", h=0.9)
    b.shape(box(-1.75, -0.32, 1.75, 0.12, 0.1), "#F4A9A0", "#A5463C", 1.1)
    for x in np.arange(-1.5, 1.6, 0.3):
        b.stroke([(x, -0.3), (x, 0.1)], "#FFFFFF", 1.2, soft=False)
    Art(c).dot((9.2, 2.35), 0.27, PEOPLE["grandfather"]["skin"], INK, 1.1)
    a = Art(c)
    for x0, y0, x1, y1 in ((3.6, y, 7.3, y), (6.55, 2.45, 10.0, 3.99)):
        for t in np.arange(0, 1, 0.16):
            p, d = np.array((x0, y0)), np.array((x1 - x0, y1 - y0))
            a.stroke([p + t * d, p + (t + 0.09) * d], "#D9662B", 2.2, soft=False)
    c.path(box(0.05, 0.05, 13.41, h, 0.3), closed=True, color="#C9B99C", width=1.0, layer=MAIN)
