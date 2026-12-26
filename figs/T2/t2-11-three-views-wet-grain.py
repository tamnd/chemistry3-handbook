"""T2, Chapter 11, fig:scd-three-views-wet-grain. Wet sand: a dish that turns pale in patches, water in the corners between the grains, and
the curve of the scale."""

import math

from _t2 import BACK, FILL, WATER, page, tint, words
from _t2_01 import graph
from _t2_11 import SAND, TRAY, dot, grains
from chb.figlib import FULL, figure


@figure("t2-11-three-views-wet-grain", size=(FULL, 2.9), kind="three-views",
        alt="Three panels. What you see: a dish of sand with dark wet patches and pale dry ones. What the grains do: water sits in "
            "the corners between round grains. What the curve says: a straight fall that bends and gets flat.")
def views(c):
    page(c, FULL, 2.9)
    for x, name in ((2.2, "what you see"), (6.75, "between the grains"), (11.2, "what the scale says")):
        words(c, x, 6.9, name)
    c.circle((2.2, 3.7), 1.75, color="ink", width=1.4)
    c.circle((2.2, 3.7), 1.65, color=None, fill=tint(SAND, 0.72), layer=BACK)
    for x, y, r in ((1.7, 4.3, 0.75), (2.35, 4.1, 0.6), (2.9, 3.0, 0.55), (1.6, 2.9, 0.4)):
        c.circle((x, y), r, color=None, fill=tint(SAND, 0.15), layer=FILL)
    words(c, 2.2, 1.5, "dark is wet, pale is dry")
    R = 0.78
    middle = [(5.55 + 1.6 * i + 0.8 * (j % 2), 2.35 + 1.386 * j) for j in range(3) for i in range(2)]
    for i, p in enumerate(middle):
        for q in middle[i + 1:]:
            d = math.dist(p, q)
            if d < 1.65:
                m, u = ((p[0] + q[0]) / 2, (p[1] + q[1]) / 2), ((q[0] - p[0]) / d, (q[1] - p[1]) / d)
                at = lambda s, t, m=m, u=u: (m[0] + s * u[0] - t * u[1], m[1] + s * u[1] + t * u[0])
                c.polygon([at(-0.17, 0.36), at(0, 0.27), at(0.17, 0.36), at(0.17, -0.36), at(0, -0.27), at(-0.17, -0.36)], fill=tint(WATER, 0.35), color=WATER, width=0.6, layer=BACK)
    grains(c, middle, R, k=0.75, width=0.9)
    words(c, 6.75, 1.0, "water in the corners", colour=WATER)
    g = graph(c, (10.0, 1.9, 12.9, 5.6), (0, 14), (0, 0.65), [], [], "time", "water in the sand", low=0.4)
    c.path([g(t / 10, TRAY.water(t / 10)) for t in range(136)], color=WATER, width=1.9)
    dot(c, g(TRAY.bend, 0.15), "ink")
    words(c, *g(7.0, 0.23), "the bend", pos="right")
