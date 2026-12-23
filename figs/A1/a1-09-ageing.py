"""A1, Chapter 9, fig:grv-ageing. The same place in the evening and the next morning: small crystals are gone, large ones have grown."""

import math

import numpy as np
from _a1_09 import STRUT, W, box, head, page

from chb.figlib import FULL, figure

H = 2.5
BIG, SMALL, N_SMALL = 0.78, 0.2, 36
PLACES = ((1.35, 1.3), (4.6, 1.75), (2.75, 3.05))
GROWN = math.sqrt(BIG ** 2 + N_SMALL * SMALL ** 2 / len(PLACES))
assert abs(len(PLACES) * GROWN ** 2 - len(PLACES) * BIG ** 2 - N_SMALL * SMALL ** 2) < 1e-9


def square(c, x, y, a, t=0.0, **kw):
    r = a / math.sqrt(2)
    c.polygon([(x + r * math.cos(t + (k + 0.5) * math.pi / 2), y + r * math.sin(t + (k + 0.5) * math.pi / 2)) for k in range(4)], **kw)


@figure("a1-09-ageing", size=(FULL, H), aspect="auto", kind="particles",
        alt="Two pictures of the same place. In the evening three crystals of middle size and 36 tiny ones. In the morning the tiny ones are gone, only pale outlines show where they were, "
            "and the three crystals are larger. Together they cover the same area as before.")
def ageing(c):
    page(c, FULL, H)
    s, rng, small = W / 2, np.random.default_rng(14), []
    for _ in range(50000):
        x, y = rng.uniform(0.35, s - 0.35), rng.uniform(0.35, 4.0)
        if all(math.hypot(x - a, y - b) > 0.9 for a, b in PLACES) and all(math.hypot(x - a, y - b) > 0.36 for a, b, _ in small):
            small.append((x, y, rng.uniform(0, 1.5)))
        if len(small) == N_SMALL:
            break
    assert len(small) == N_SMALL
    head(c, (0.5 * s, 1.5 * s), 5.85, ("in the evening", "the next morning"))
    for i in (0, 1):
        box(c, i * s + 0.15, 1.0, (i + 1) * s - 0.15, 5.4, fill="#EFF6FF")
        for x, y, t in small:
            if i:
                square(c, s + x, y + 1.05, SMALL, t, fill=None, color="#CBD5E1", width=0.6)
            else:
                square(c, x, y + 1.05, SMALL, t, fill="white", color="#475569", width=0.8)
        for k, (x, y) in enumerate(PLACES):
            square(c, i * s + x, y + 1.05, GROWN if i else BIG, 0.3 * k, fill="white", color="#475569", width=1.1)
    c.text((0.5 * s, 0.45), STRUT + "3 larger and 36 tiny crystals", color="mutedtext")
    c.text((1.5 * s, 0.45), STRUT + "3 crystals, the same mass", color="mutedtext")
