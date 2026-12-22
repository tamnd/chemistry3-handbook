"""F4, Chapter 6, fig:dep-paper-chair. The template of the paper chair at its full size, and the two chairs that it folds into."""

import math

import numpy as np
from _f4_06 import TETRA, page

from chb.figlib import FULL, figure, models, tint
from chb.figlib import physics as ph

SIDE = 4.0                                                      # the bond, in centimetres
LONG = 2 * SIDE * math.sin(math.radians(TETRA / 2))             # corner 2 to corner 6
FLAP = SIDE * math.cos(math.radians(TETRA / 2))                 # the height of a flap
FOLD = math.radians(180 - TETRA / 2 - 70.53)                    # the bend at a fold: 54.7 degrees
assert (round(LONG, 1), round(FLAP, 1), round(math.degrees(FOLD), 1)) == (6.5, 2.3, 54.7)
RED, BLUE = "#C8403B", "#2F6BD0"


def corners(first, last):
    """The six corners in space, y to the back and z up. first and last are the bends of the flaps of corner 1 and corner 4."""
    x, y = LONG / 2, SIDE / 2
    out = [(0, y + FLAP * math.cos(first), FLAP * math.sin(first)), (x, y, 0), (x, -y, 0),
           (0, -y - FLAP * math.cos(last), FLAP * math.sin(last)), (-x, -y, 0), (-x, y, 0)]
    return [np.array(p) for p in out]


for one, four in ((FOLD, -FOLD), (-FOLD, FOLD)):                # all bonds and all angles are those of the chair
    p = corners(one, four)
    for k in range(6):
        a, b = p[k - 1] - p[k], p[(k + 1) % 6] - p[k]
        assert abs(np.linalg.norm(a) - SIDE) < 1e-9 and abs(a @ b / SIDE ** 2 + 1 / 3) < 1e-4


@figure("f4-06-paper-chair", size=(FULL, 3.6), aspect="auto", kind="drawing",
        alt="A paper template: a rectangle of 6.5 by 4.0 cm with a flat triangle on each long side, 2.3 cm high. The corners have "
            "the numbers 1 to 6 with the clock, with red dots at 1, 3 and 5 and blue dots at 2, 4 and 6. The two long sides are fold lines. "
            "Beside it the paper folded with corner 1 up and corner 4 down, and folded the other way.")
def paper_chair(c):
    page(c, FULL, 3.6, low=0.0)
    o = np.array([3.55, 4.6])
    flat = [o + p[:2] for p in corners(0, 0)]
    c.path(flat, closed=True, width=1.2, fill=tint("accent", 0.93))
    for a, b in ((1, 5), (2, 4)):
        c.segment(flat[a], flat[b], color="accent", width=0.9, dash="dashed")
    for k, p in enumerate(flat):
        d = (o - p) / np.linalg.norm(o - p)
        c.circle(p + 0.62 * d, 0.13, n=24, fill=RED if k % 2 == 0 else BLUE, color=None)
        c.text(p + 1.05 * d, str(k + 1))
    ph.dimension(c, tuple(flat[5] + (0.35, 0)), tuple(flat[4] + (0.35, 0)))
    c.text(flat[5] + (0.98, -2.0), "4.0 cm", color="mutedtext")
    c.text(o + (0.4, 2.27), "6.5 cm, fold", color="accent")
    c.text(o + (0.4, -2.27), "fold", color="accent")
    for y, bends, words in ((6.5, (FOLD, -FOLD), "1 up, 4 down"), (2.4, (-FOLD, FOLD), "1 down, 4 up")):
        q = [np.array([10.4, y]) + 0.52 * models.view(p[[1, 2, 0]], 22, 16)[:2] for p in corners(*bends)]
        for part, shade in (((0, 1, 5), 0.8), ((1, 2, 4, 5), 0.93), ((2, 3, 4), 0.8)):
            c.path([q[k] for k in part], closed=True, width=1.0, fill=tint("accent", shade))
        m = sum(q) / 6
        for k in range(6):
            c.text(q[k] + 0.3 * (q[k] - m) / np.linalg.norm(q[k] - m), str(k + 1))
        c.text((10.4, y - 1.75), words, color="mutedtext")
