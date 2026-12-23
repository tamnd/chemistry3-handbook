"""S1, Chapter 9, fig:grn-beach-hand-grain. The beach, a hand with sand, and the grains in a hand lens."""

import numpy as np
from _s1 import CM, INK, PEOPLE, WATER, WATER_EDGE, Art, box, lens, number, page, spline, strip, tube
from _s1_09 import HEAPS, dots, heap, view

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s1-09-beach-hand-grain", size=(FULL, 2.75), kind="drawing",
        alt="Three pictures. One: a beach with yellow sand, the blue sea and the sky. Two: a hand with a little heap of sand. Three: a hand lens shows the "
            "same sand, and each grain is a small round stone.")
def beach_hand_grain(c):
    page(c, FULL, 2.75)
    b = strip(c, 3, FULL, 2.75, wall="#FFF6E3")
    x0, y0, x1, y1 = b[0]                                                            # the beach
    r, a = box(x0, y0, x1, y1, 0.3), Art(c)
    a.shape(r, "#DCEFF8", None)
    a.shape(np.array([(x, min(y, 4.3)) for x, y in r]), "#6DB6DA", None)
    for y in (3.9, 3.45):
        a.stroke([(x0 + 0.5, y), (x0 + 0.9, y + 0.1), (x0 + 1.3, y), (x0 + 1.7, y + 0.1), (x0 + 2.1, y)], "#FFFFFF", 1.6)
    shore = spline([(x0, 2.7), (x0 + 1.0, 2.95), (x0 + 2.4, 2.75), (x0 + 3.4, 3.2), (x1, 3.1)], closed=False)
    low = np.array([(x, y) for x, y in r if y < 1.0])
    beach = np.array([*shore, *low[np.argsort(-np.arctan2(low[:, 0] - x0 - 2.0, 1.0 - low[:, 1] + 0.01))]])
    a.shape(beach, HEAPS["sand"][0], None)
    dots(a, beach, "sand", gap=0.17)
    a.stroke(shore, "#FFFFFF", 3.0, soft=False)
    c.path(box(*b[0], 0.3), closed=True, color="#C9B99C", width=1.0)
    number(c, (x0 + 0.5, y1 - 0.5), 1)
    Art(c).dot((x0 + 3.5, 6.1), 0.42, "#F8D24A", "#D9A520", 1.2)
    v = PEOPLE["mai"]                                                                # the hand
    x0, y0, x1, y1 = b[1]
    a = Art(c, ((x0 + x1) / 2 + 0.1, 2.5))
    a.shape(np.clip(tube([(-3.0, -1.25), (-1.5, -0.75)], 1.3, 1.15), (x0 - a.at[0] + 0.03, y0 - a.at[1] + 0.03), (9, 9)), v["top"], INK, 1.3)
    for y, k in ((0.12, 0.95), (-0.08, 1.12), (-0.3, 1.06)):
        a.shape(tube([(0.2, y - 0.25), (k, y), (k + 0.42, y + 0.32)], 0.46, 0.36), v["skin"], INK, 1.1)
    a.shape(spline([(-1.7, -0.85), (-1.2, -0.1), (-0.5, 0.12), (0.6, 0.02), (0.95, -0.2), (0.7, -0.72), (-0.3, -0.95), (-1.2, -1.2)]), v["skin"], INK, 1.2)
    a.shape(tube([(-0.75, 0.0), (-0.95, 0.5), (-0.7, 0.85)], 0.44, 0.36), v["skin"], INK, 1.1)
    heap(Art(c, a.T((0.1, 0.02))[0]), "sand", 0.72)
    c.path([(x0, y0 + 0.3), (x0, y1 - 0.3)], color="#C9B99C", width=1.6)
    x0, y0, x1, y1 = b[2]                                                            # the lens
    p = (x0 + 2.05, 3.55)
    view(c, p, 1.6, "sand", 10, 0.8, seed=5)
    lens(c, p, 1.6, handle=-58)
