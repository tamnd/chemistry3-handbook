"""S1, Chapter 8, fig:bnd-sponge-near. The holes of a sponge under a hand lens, open and squashed."""

import math

import numpy as np
from _s1 import Art, card, lens, oval, page
from _s1_08 import SPONGE, SPONGE_LINE

from chb.figlib import FULL, figure

COLOURS = "real"


def holes(a, r, flat):
    """Holes of a sponge in the circle of radius r; `flat` squashes them from above."""
    a.shape(oval((0, 0), r, r, n=80), SPONGE, None)
    rng = np.random.default_rng(8)
    spots = []
    for _ in range(4000):
        x, y = rng.uniform(-2.2, 2.2), rng.uniform(-6.5, 6.5)
        q = rng.choice((0.42, 0.3, 0.2))
        if all(math.hypot(x - u, y - v) > q + s + 0.09 for u, v, s in spots):
            spots.append((x, y, q))
    for x, y, q in spots:
        p = oval((x, y * flat), q, 0.92 * q * flat, turn=0 if flat < 1 else 20)
        d = np.hypot(*p.T)
        if d.min() > r - 0.04:
            continue
        a.shape(p * np.minimum(1, (r - 0.03) / np.maximum(d, 1e-9))[:, None], "#FFF6D6" if flat == 1 else "#B98F2C", SPONGE_LINE, 1.0)


@figure("s1-08-sponge-near", size=(FULL, 2.2), kind="drawing",
        alt="Two hand lenses over a sponge. On the left nobody squashes it, and its holes are round and wide. On the right it is squashed, and the same holes are flat and nearly shut.")
def sponge_near(c):
    page(c, FULL, 2.2)
    for k, w in enumerate(("let go", "squashed")):
        x = 0.05 + 6.76 * k
        card(c, x, 0.05, x + 6.6, 5.54, w, fill="#FFF6E3")
        p, r = (x + 2.9, 3.2), 1.95
        holes(Art(c, p), r, 1.0 if k == 0 else 0.3)
        lens(c, p, r, handle=-38)
