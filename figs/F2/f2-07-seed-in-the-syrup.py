"""F2, Chapter 7, fig:cry-seed-in-the-syrup. Six-sided tiles for molecules: a few that meet and part, and a seed with places for them."""

import math
import random

from _f2_07 import GOOD, PALE, PUSH, tint
from _f2_07_curves import SUGAR_COLOUR

from chb.figlib import FULL, figure

R = 0.5
STEP = R * math.sqrt(3)


def tile(c, p, turn=0.0, fill=0.55, colour=SUGAR_COLOUR):
    c.path([(p[0] + 0.94 * R * math.cos(math.radians(60 * k + 30 + turn)), p[1] + 0.94 * R * math.sin(math.radians(60 * k + 30 + turn))) for k in range(6)], closed=True,
           fill=tint(colour, fill), color=colour, width=0.7)


def place(at, i, j):
    """The place in column i and row j of a crystal of tiles."""
    return at[0] + STEP * (i + 0.5 * (j % 2)), at[1] + 1.5 * R * j


def free(c, box, n, away, seed):
    """Tiles alone in the syrup, turned at random, and not near the places in `away`."""
    r, put = random.Random(seed), []
    for _ in range(20000):
        if len(put) == n:
            break
        p = (r.uniform(box[0], box[1]), r.uniform(box[2], box[3]))
        if all(math.dist(p, q) > 1.35 for q in put) and all(math.dist(p, q) > 1.3 for q in away):
            put.append(p)
            tile(c, p, r.uniform(0, 60), 0.8)
    assert len(put) == n


@figure("f2-07-seed-in-the-syrup", size=(FULL, 2.6), panels=2, kind="particles",
        alt="Two boxes with six-sided tiles for sugar molecules. In the left box the tiles are apart, two of them touch, and an arrow shows that one leaves again. In the right box a block of ordered "
            "tiles stands at the ground, and arrows lead three free tiles to empty places in its outline.")
def seed(a, b):
    for c in (a, b):
        c.view(-0.2, 10.4, -0.2, 8.4)
        c.path([(0, 0), (10.2, 0), (10.2, 8.2), (0, 8.2)], closed=True, fill=PALE, color="muted", width=0.6)
    pair = [(4.6, 4.2), (4.6 + STEP, 4.2)]
    for p in pair:
        tile(a, p, 0, 0.45)
    a.arrow((5.95, 4.45), (7.1, 5.0), color=PUSH, width=1.4)
    free(a, (0.8, 9.4, 0.8, 7.4), 17, pair + [(6.4, 4.6), (7.2, 5.0)], 5)
    rows = [range(0, 7), range(0, 6), range(1, 6), range(1, 4), range(2, 4)]
    at, block = (2.2, 0.6), []
    for j, row in enumerate(rows):
        for i in row:
            block.append(place(at, i, j))
            tile(b, block[-1], 0, 0.45)
    holes = [((4, 3), (8.0, 5.0)), ((1, 4), (2.3, 5.6)), ((6, 1), (9.3, 3.3))]
    for (i, j), start in holes:
        end = place(at, i, j)
        b.path([(end[0] + 0.9 * R * math.cos(math.radians(60 * k + 30)), end[1] + 0.9 * R * math.sin(math.radians(60 * k + 30))) for k in range(6)], closed=True, color=GOOD, width=0.9, dash="dashed")
        tile(b, start, 20, 0.8)
        d = math.dist(start, end)
        b.arrow((start[0] + (end[0] - start[0]) * 0.62 / d, start[1] + (end[1] - start[1]) * 0.62 / d), (start[0] + (end[0] - start[0]) * (d - 0.25) / d, start[1] + (end[1] - start[1]) * (d - 0.25) / d),
                color=GOOD, width=1.4)
    way = [(s[0] + (place(at, *h)[0] - s[0]) * k / 4, s[1] + (place(at, *h)[1] - s[1]) * k / 4) for h, s in holes for k in range(5)]
    free(b, (0.8, 9.4, 0.8, 7.4), 8, block + way, 9)
