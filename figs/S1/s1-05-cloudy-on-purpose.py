"""S1, Chapter 5, fig:clr-cloudy-on-purpose. A bathroom window of cloudy glass and a lampshade."""

import numpy as np
from _s1 import MAIN, Art, box, ground, page, table
from _s1_05 import frame, ghost, lampshade

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s1-05-cloudy-on-purpose", size=(FULL, 2.4), kind="drawing",
        alt="Two pictures. Left: a bath tub under a window of cloudy glass; behind the glass is a soft shape of a tree. Right: a lamp on a table, and its cloudy shade glows.")
def cloudy_on_purpose(c):
    page(c, FULL, 2.4)
    a = Art(c)
    ground(c, 0.05, 0.05, 6.58, 6.05, floor=0.9, wall="#DCEBEF")
    for x in (1.35, 2.65, 3.95, 5.25):                       # the tiles
        a.stroke([(x, 0.95), (x, 6.0)], "#C3D8DE", 0.9, soft=False)
    for y in (2.2, 3.5, 4.8):
        a.stroke([(0.1, y), (6.53, y)], "#C3D8DE", 0.9, soft=False)
    frame(a, 1.95, 2.95, 4.7, 5.45, "cloudy")
    ghost(c, lambda pen: (Art(pen).shape(box(3.2, 3.4, 3.5, 4.0, 0.05), "x"), Art(pen).dot((3.35, 4.45), 0.62, "x")), dark="#A9C3AE", soft=14)
    a.shape(np.array([(0.75, 2.3), (5.9, 2.3), (5.5, 0.75), (1.15, 0.75)]), "#FFFFFF", "#6B7480", 1.4)
    a.shape(box(0.55, 2.2, 6.1, 2.48, 0.12), "#FFFFFF", "#6B7480", 1.4)
    for x in (1.45, 5.0):
        a.shape(box(x, 0.45, x + 0.3, 0.75, 0.05), "#BFC8D2", "#6B7480", 1.1)
    ground(c, 6.88, 0.05, 13.41, 6.05, floor=0.9, wall="#EFE3CC")
    table(c, 7.6, 12.7, 2.2, 0.7, leg=0.5)
    lampshade(Art(c, (10.15, 1.85), 1.4), lit=True)
    for x0, x1 in ((0.05, 6.58), (6.88, 13.41)):
        a.c.path(box(x0, 0.05, x1, 6.05, 0.3), closed=True, color="#C9B99C", width=1.0, layer=MAIN)
