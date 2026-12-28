"""P8, Chapter 10, fig:stl-path. A walk without an aim, and a tenth of it under a lens."""

import random

from _p8_10 import GRAIN, RED, page, says, words

from chb.figlib import figure


@figure("p8-10-path-of-a-grain", size=(5.3, 3.1), kind="particles",
     alt="Left a tangled path of a grain with a small box around its last tenth. Right this tenth is drawn larger. It looks as tangled as the whole path.")
def path_of_a_grain(c):
    page(c, 5.3, 3.1)
    rng = random.Random(41)
    pts = [(0.0, 0.0)]
    for _ in range(3000):
        x, y = pts[-1]
        pts.append((x + rng.gauss(0, 1), y + rng.gauss(0, 1)))
    def fit(q, x0, x1, y0, y1):
        xs, ys = [a for a, _ in q], [b for _, b in q]
        k = min((x1 - x0) / (max(xs) - min(xs)), (y1 - y0) / (max(ys) - min(ys)))
        ox, oy = (x0 + x1) / 2 - k * (max(xs) + min(xs)) / 2, (y0 + y1) / 2 - k * (max(ys) + min(ys)) / 2
        return k, ox, oy
    k, ox, oy = fit(pts, 0.6, 6.4, 0.9, 6.9)
    c.path([(ox + k * x, oy + k * y) for x, y in pts[::4]], color=GRAIN, width=0.5)
    part = pts[1500:1801]
    box = [ox + k * min(x for x, _ in part) - 0.08, ox + k * max(x for x, _ in part) + 0.08, oy + k * min(y for _, y in part) - 0.08, oy + k * max(y for _, y in part) + 0.08]
    c.path([(ox + k * x, oy + k * y) for x, y in part[::2]], color=RED, width=0.6)
    c.path([(box[0], box[2]), (box[1], box[2]), (box[1], box[3]), (box[0], box[3])], closed=True, color=RED, width=1.2)
    m, mx, my = fit(part, 7.7, 12.7, 1.2, 6.6)
    c.path([(mx + m * x, my + m * y) for x, y in part], color=RED, width=0.7)
    c.path([(7.4, 0.9), (13.0, 0.9), (13.0, 6.9), (7.4, 6.9)], closed=True, color=RED, width=1.2)
    c.segment((box[1], box[3]), (7.4, 6.9), color=RED, width=0.6, dash="dashed")
    c.segment((box[1], box[2]), (7.4, 0.9), color=RED, width=0.6, dash="dashed")
    words(c, 3.5, 7.4, "3000 steps")
    words(c, 10.2, 7.4, "300 of them, larger")
    says(c, 13.2, 0.4, "simulated")
