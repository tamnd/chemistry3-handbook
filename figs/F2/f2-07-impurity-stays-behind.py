"""F2, Chapter 7, fig:cry-impurity-stays-behind. The same molecules and the same dirt, dissolved and after a crystal has grown."""

import importlib
import math
import random

from _f2_07 import PALE
from _f2_07_clean import PRODUCT, spot

from chb.figlib import FULL, figure

_seed = importlib.import_module("f2-07-seed-in-the-syrup")
tile, place, R = _seed.tile, _seed.place, _seed.R
TILES, SPOTS = 28, 9
BOX = (0.8, 9.4, 0.8, 7.4)


def scatter(n, away, seed, gap, far):
    """n places at random, apart from one another and from the places in `away`."""
    rnd, put = random.Random(seed), []
    for _ in range(60000):
        if len(put) == n:
            return put
        p = (rnd.uniform(*BOX[:2]), rnd.uniform(*BOX[2:]))
        if all(math.dist(p, q) > gap for q in put) and all(math.dist(p, q) > far for q in away):
            put.append(p)
    raise ValueError("no room")


@figure("f2-07-impurity-stays-behind", size=(FULL, 2.6), panels=2, kind="particles",
        alt="Two boxes with the same 28 six-sided tiles and the same 9 dark dots. In the left box all of them are mixed at random. In the right box 25 tiles form an ordered block at the ground, "
            "and the 9 dots are outside of it, together with 3 tiles.")
def both(a, b):
    for c in (a, b):
        c.view(-0.2, 10.4, -0.2, 8.4)
        c.path([(0, 0), (10.2, 0), (10.2, 8.2), (0, 8.2)], closed=True, fill=PALE, color="muted", width=0.6)
    rnd = random.Random(2)
    free = scatter(TILES, [], 3, 1.12, 0)
    for p in free:
        tile(a, p, rnd.uniform(0, 60), 0.75, PRODUCT)
    dots = scatter(SPOTS, free, 8, 0.8, 0.72)
    for p in dots:
        spot(a, p)
    rows = [range(0, 7), range(0, 6), range(0, 5), range(1, 5), range(1, 4)]
    block = [place((2.3, 0.6), i, j) for j, row in enumerate(rows) for i in row]
    for p in block:
        tile(b, p, 0, 0.45, PRODUCT)
    left = scatter(TILES - len(block), block, 12, 2.4, 1.5)
    assert len(block) == 25 and len(left) == 3
    for p in left:
        tile(b, p, rnd.uniform(0, 60), 0.75, PRODUCT)
    for p in scatter(SPOTS, block + left, 21, 1.3, 1.0):
        spot(b, p)
