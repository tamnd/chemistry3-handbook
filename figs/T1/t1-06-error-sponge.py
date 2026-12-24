"""T1, Chapter 6, the wrong ideas. Air as a sponge, crossed out, and air as a nearly empty space over water."""

import random

from _t1 import page
from _t1_06 import PALE, WATER, cross, crowd, panel, tint, words

from chb.figlib import FULL, figure
from chb.figlib import particles as pt

H = 3.4
SPONGE = "#C99A2E"


def sponge(c, x, y, w, h, r, n, seed):
    c.rounded_rect(x, y, x + w, y + h, 0.25, color=SPONGE, width=1.4, fill=tint(SPONGE, 0.5))
    luck = random.Random(seed)
    for u, v, _ in pt.scatter([[(r * luck.uniform(0.8, 1.1), 0.0, 0.0)] for _ in range(n)], (x + 0.1, y + 0.1, x + w - 0.1, y + h - 0.1), seed=seed, gap=0.06):
        c.circle((u, v), 0.9 * r, color=WATER, width=0.7, fill=tint(WATER, 0.6))


@figure("t1-06-error-sponge", size=(FULL, H), kind="particles",
        alt="Left, crossed out: a small sponge with small holes for cold air and a larger sponge with large holes for warm air. Right: two boxes with the same six molecules of air over liquid water. In the cold box three molecules of water are in the gas, in the warm box eight. Both boxes are nearly empty.")
def way(c):
    page(c, FULL, H)
    panel(c, 0.2, 0.2, 5.0, 8.4, "not so")
    sponge(c, 1.4, 5.35, 2.4, 1.6, 0.13, 14, 3)
    sponge(c, 0.95, 1.4, 3.3, 2.6, 0.27, 14, 5)
    words(c, 2.6, 7.3, "cold air")
    words(c, 2.6, 0.95, "warm air")
    cross(c, 0.6, 1.3, 4.6, 7.0, 2.6)
    panel(c, 5.3, 0.2, 13.25, 8.4, "but so")
    for x, n, name, seed in ((5.6, 3, "cold", 5), (9.45, 8, "warm", 11)):
        w, y0, y1 = 3.5, 1.4, 7.5
        c.path([(x, y0), (x + w, y0), (x + w, y0 + 1.3), (x, y0 + 1.3)], closed=True, color=None, fill=PALE)
        c.path([(x, y0), (x + w, y0), (x + w, y1), (x, y1)], closed=True, width=1.2)
        c.segment((x, y0 + 1.3), (x + w, y0 + 1.3), color=WATER, width=1.0)
        crowd(c, x + 0.15, y0 + 0.15, x + w - 0.15, y0 + 1.22, 9, 4, r=0.12, seed=seed)
        pt.fill(c, pt.Vessel(box=(x + 0.12, y0 + 1.5, x + w - 0.12, y1 - 0.12)), {"H2O": n, "N2": 5, "O2": 1}, r=0.14, seed=seed, gap=0.15)
        words(c, x + w / 2, 0.98, name)
    pt.not_to_scale(c, (9.27, 0.52))
