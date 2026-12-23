"""S1, Chapter 9, fig:grn-stone-to-sand. From a rock to sand. It takes a long time."""

import numpy as np
from _s1 import MATERIALS, Art, box, dense, number, page, spline, strip
from _s1_09 import HEAPS, dots, pebble

from chb.figlib import FULL, figure

COLOURS = "real"


def sea(c, b, y, n, sand=False):
    """The sky, the sea up to y and the shore in front, in picture n."""
    x0, y0, x1, y1 = b
    r, a = box(x0, y0, x1, y1, 0.3), Art(c)
    a.shape(r, "#DCEFF8", None)
    a.shape(np.array([(x, min(v, y)) for x, v in r]), "#6DB6DA", None)
    for q in (y - 0.4, y - 0.85):
        a.stroke([(x0 + 2.3, q), (x0 + 2.7, q + 0.1), (x0 + 3.1, q), (x0 + 3.5, q + 0.1), (x0 + 3.9, q)], "#FFFFFF", 1.6)
    top = spline([(x0, 1.75), (x0 + 1.4, 1.95), (x0 + 2.8, 1.7), (x1, 1.9)], closed=False)
    low = np.array([(x, y) for x, y in r if y < 1.0])
    p = np.array([*top, *low[np.argsort(-np.arctan2(low[:, 0] - x0 - 2.0, 1.0 - low[:, 1] + 0.01))]])
    a.shape(p, HEAPS["sand"][0] if sand else "#C9C2B6", None)
    if sand:
        dots(a, p, "sand", gap=0.15)
    a.stroke(top, "#FFFFFF", 3.2, soft=False)
    c.path(r, closed=True, color="#C9B99C", width=1.0)
    number(c, (x0 + 0.5, y1 - 0.5), n)
    return a, x0


@figure("s1-09-stone-to-sand", size=(FULL, 2.6), kind="drawing",
        alt="Three pictures at the sea. One: a big rock, and pieces that have broken off lie at its foot. Two: waves roll round pebbles. Three: a beach of "
            "sand.")
def stone_to_sand(c):
    page(c, FULL, 2.6)
    b = strip(c, 3, FULL, 2.6)
    a, x = sea(c, b[0], 3.6, 1)
    rock = dense([(x + 0.06, 1.3), (x + 0.06, 5.0), (x + 0.7, 5.15), (x + 1.3, 4.75), (x + 1.75, 3.9), (x + 1.65, 3.1), (x + 2.15, 2.4), (x + 2.3, 1.3)], 0.25)
    a.made(rock, "stone")
    a.stroke([(x + 0.75, 5.1), (x + 0.95, 4.2), (x + 0.7, 3.5), (x + 1.0, 2.6)], MATERIALS["stone"][1], 1.6)
    a.stroke([(x + 0.95, 4.2), (x + 1.7, 3.8)], MATERIALS["stone"][1], 1.6)
    for p in ([(2.5, 0.9), (3.3, 0.85), (3.45, 1.35), (3.0, 1.65), (2.55, 1.4)], [(1.5, 0.5), (2.2, 0.45), (2.25, 0.95), (1.75, 1.1)], [(3.55, 0.5), (4.0, 0.5), (3.95, 0.85), (3.6, 0.9)], [(0.6, 0.55), (1.05, 0.5), (1.1, 0.9), (0.7, 0.95)]):
        a.made(np.array([(x + u, v) for u, v in p]), "stone")
    a, x = sea(c, b[1], 3.6, 2)
    for i, (u, v, r) in enumerate(((0.6, 1.5, 0.36), (1.35, 1.65, 0.3), (2.05, 1.5, 0.36), (2.85, 1.55, 0.32), (3.6, 1.6, 0.34), (0.95, 0.95, 0.34), (1.7, 1.0, 0.36), (2.5, 0.95, 0.36), (3.25, 1.0, 0.34), (3.85, 0.95, 0.27), (0.5, 0.5, 0.28), (1.25, 0.45, 0.28), (2.05, 0.45, 0.28), (2.95, 0.45, 0.28), (3.6, 0.45, 0.25))):
        pebble(a, (x + u, v), r, seed=i, fill=("#B4AFA8", "#9C968D", "#C9C2B6")[i % 3])
    a, x = sea(c, b[2], 3.6, 3, sand=True)
