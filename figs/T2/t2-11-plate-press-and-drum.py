"""T2, Chapter 11, fig:scd-plate-press-and-drum. A plate press with many thin cakes and a drum filter with its blade, each as a model with a
person beside it."""

import math

from _t2 import BACK, GREY, WATER, page, tint, words
from _t2_01 import person, rect
from _t2_11 import SAND, drop
from chb.figlib import FULL, figure


@figure("t2-11-plate-press-and-drum", size=(FULL, 3.1), kind="apparatus",
        alt="On the left a row of upright plates between two heavy ends, with a thin cake between each two plates. On the right a "
            "drum that dips into a trough of slurry. A thin cake goes round with it, and a blade takes the cake off.")
def views(c):
    page(c, FULL, 3.1)
    c.segment((0.2, 0.9), (13.2, 0.9), color=tint(GREY, 0.3), width=0.8, layer=BACK)
    words(c, 3.5, 7.4, "plate press: many thin cakes")
    words(c, 10.0, 7.4, "drum filter: the cake goes off early")
    person(c, 0.75, 0.9, 2.9)
    x0, n, step = 1.9, 8, 0.5
    rect(c, x0 - 0.35, 1.7, x0, 4.6, colour="ink", fill=GREY, k=0.5, width=1.2)
    rect(c, x0 + n * step + 0.2, 1.7, x0 + n * step + 0.55, 4.6, colour="ink", fill=GREY, k=0.5, width=1.2)
    for i in range(n + 1):
        rect(c, x0 + i * step, 1.95, x0 + i * step + 0.2, 4.3, colour="ink", fill=GREY, k=0.85, width=0.8)
        if i < n:
            rect(c, x0 + i * step + 0.2, 2.05, x0 + i * step + 0.5, 4.2, colour=None, fill=SAND, k=0.4, width=0)
        drop(c, x0 + i * step + 0.1, 1.5, r=0.08)
    c.path([(x0 - 0.6, 3.1), (x0 - 0.35, 3.1)], color=SAND, width=2.6)
    for x in (x0 - 0.2, x0 + n * step + 0.4):
        c.segment((x, 0.9), (x, 1.7), color="ink", width=1.4)
    c.segment((x0 - 0.3, 4.95), (x0 + n * step + 0.5, 4.95), color="ink", width=1.6)
    words(c, x0 + 2.1, 5.7, "slurry in, one push for all", colour=SAND)
    c.arrow((x0 - 0.9, 5.4), (x0 - 0.25, 4.7), color=SAND, width=1.5)
    words(c, x0 + 2.1, 1.15, "clear liquid", colour=WATER)
    # the drum
    m, r = (10.3, 3.6), 1.75
    person(c, 7.35, 0.9, 2.6)
    rect(c, 8.3, 1.2, 12.3, 2.9, colour=None, fill=SAND, k=0.7, width=0, layer=BACK)
    c.path([(8.3, 3.1), (8.3, 1.2), (12.3, 1.2), (12.3, 3.1)], color="ink", width=1.4)
    c.circle(m, r, color="ink", width=1.4, fill="#FFFFFF")
    at = lambda a, q: (m[0] + q * math.cos(math.radians(a)), m[1] + q * math.sin(math.radians(a)))
    grow = lambda i: 0.05 + 0.25 * min(i / 25, 1)
    c.path([at(-155 + 5 * i, r) for i in range(56)] + [at(-155 + 5 * i, r + grow(i)) for i in reversed(range(56))], closed=True, color=SAND, width=0.7, fill=tint(SAND, 0.35))
    c.arc(m, 1.1, 100, 350, color="ink", width=1.2, arrow="->")
    words(c, *m, "sucks", colour=WATER)
    c.polygon([at(125, r + 0.03), (8.35, 5.75), (8.05, 5.5)], fill=tint(GREY, 0.5), color="ink", width=1.1)
    c.arrow((8.2, 5.35), (7.75, 4.75), color=SAND, width=1.8)
    words(c, 8.0, 6.2, "blade")
    words(c, 11.75, 5.65, "thin cake", pos="right", colour=SAND)
    words(c, 11.5, 1.55, "slurry", colour="ink")
