"""S1, Chapter 11, fig:new-shirt-three-jobs. Sam's cotton shirt, then a cloth for the table, then the filling of Teddy's pillow."""

import numpy as np
from _s1 import CM, INK, Art, box, dense, page, spline, strip, table, teddy, thing
from _s1_11 import SHIRT, bands

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s1-11-shirt-three-jobs", size=(FULL, 2.5), kind="story",
        alt="Three numbered pictures, and the same green stripes in each. One: a shirt with green stripes hangs on a hanger. Two: a square cloth with the "
            "stripes lies on a table, and a cup stands on it. Three: Teddy leans on a thick pillow. Its side is open, and pieces with green stripes look out.")
def shirt_three_jobs(c):
    page(c, FULL, 2.5)
    b1, b2, b3 = strip(c, 3, FULL, 2.5)
    x, y = (b1[0] + b1[2]) / 2, b1[1]
    a = Art(c, (x, y + 0.75), 1.68)
    a.stroke([(0, 2.35), (0.0, 2.55), (0.16, 2.66), (0.05, 2.8), (-0.1, 2.72)], INK, 1.8)
    a.stroke([(-0.6, 2.0), (0, 2.35), (0.6, 2.0)], INK, 1.8, soft=False)
    bands(a, dense(SHIRT, 0.1), 0.3, 0.16)
    x, y = (b2[0] + b2[2]) / 2, b2[1]
    table(c, b2[0] + 0.3, b2[2] - 0.3, y + 3.2, 1.35, leg=y + 0.35)
    a = Art(c, (x, y))
    q = np.array([(-1.35, 1.95), (1.35, 1.95), (1.1, 3.05), (-1.1, 3.05)])
    a.shape(q, "#FFFFFF", None)
    for k in range(5):
        u0, u1 = 0.08 + 0.2 * k, 0.18 + 0.2 * k
        e = lambda s, u: (s * (1.35 - 0.25 * u), 1.95 + 1.1 * u)
        a.shape([e(-1, u0), e(1, u0), e(1, u1), e(-1, u1)], "#3E9B5B", None)
    a.shape(q, "none", INK, 1.3)
    thing(Art(c, (x - 0.05, y + 2.4), 0.78), "cup", "pottery")
    x, y = (b3[0] + b3[2]) / 2, b3[1]
    a = Art(c, (x + 0.55, y + 0.75), 1.0, turn=0)
    a.stroke([(b3[0] - x - 0.45, -0.1), (b3[2] - x - 0.65, -0.1)], "#C9B08A", 1.4, soft=False)
    a.made(spline([(-1.35, 0.0), (0, -0.08), (1.3, 0.0), (1.42, 0.9), (1.35, 1.85), (0.9, 2.45), (0, 2.6), (-0.9, 2.45), (-1.35, 1.85), (-1.42, 0.9)]), "cloth")
    a.shape(spline([(0.62, 0.45), (1.05, 0.6), (1.2, 1.15), (1.05, 1.75), (0.62, 1.85), (0.5, 1.2)]), "#4B3A86", INK, 1.2)
    for u, v, t in ((0.72, 0.72, 20), (0.95, 1.1, -35), (0.75, 1.45, 60)):
        bands(a.sub((u, v), 0.42, turn=t), np.array([(-0.6, -0.55), (0.65, -0.5), (0.55, 0.6), (-0.55, 0.5)]), 0.36, 0.17)
    teddy(c, (x - 0.65, y + 0.62), 0.62)
