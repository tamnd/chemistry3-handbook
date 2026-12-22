"""F2, Chapter 7, fig:cry-dirt-inside. A crystal that grew slowly, and one that grew fast, with strangers in its rows and a pocket of liquid."""

import importlib
import math
import random

from _f2_07 import PALE, PUSH, WATER
from _f2_07_clean import PRODUCT, spot

from chb.figlib import FULL, figure

_seed, _stays = importlib.import_module("f2-07-seed-in-the-syrup"), importlib.import_module("f2-07-impurity-stays-behind")
tile, place, R = _seed.tile, _seed.place, _seed.R
SPOTS = 9
STRANGERS = [(2, 1), (6, 0), (1, 4)]                # places that a stranger has taken
POCKET = [(3, 3), (4, 3), (4, 2), (5, 2)]                    # places that stay empty


@figure("f2-07-dirt-inside", size=(FULL, 2.6), panels=2, kind="particles",
        alt="Two boxes, each with a crystal of ordered six-sided tiles and nine dark dots. In the left box all dots are in the liquid outside. In the right box three dots sit in the rows of the "
            "crystal in place of a tile, two more are in a hole with liquid in the middle of it, and four are outside.")
def inside(a, b):
    for c in (a, b):
        c.view(-0.2, 10.4, -0.2, 8.4)
        c.path([(0, 0), (10.2, 0), (10.2, 8.2), (0, 8.2)], closed=True, fill=PALE, color="muted", width=0.6)
    rows, at = [range(0, 9), range(0, 8), range(0, 8), range(0, 7), range(0, 6), range(0, 5)], (1.3, 0.6)
    spots = [(i, j) for j, row in enumerate(rows) for i in row]
    for c, bad, hole in ((a, [], []), (b, STRANGERS, POCKET)):
        for i, j in spots:
            if (i, j) not in bad + hole:
                tile(c, place(at, i, j), 0, 0.45, PRODUCT)
        for i, j in bad:
            spot(c, place(at, i, j), 0.17)
    m = [place(at, i, j) for i, j in POCKET]
    x, y = sum(p[0] for p in m) / 4, sum(p[1] for p in m) / 4
    for p in ((x - 0.35, y + 0.12), (x + 0.42, y - 0.2)):
        spot(b, p, 0.15)
    b.segment((8.0, 6.0), (x + 0.25, y + 0.2), color=PUSH, width=0.9)
    b.text((8.0, 6.05), "pocket", pos="above", gap=1, size="small", color=PUSH)
    block = [place(at, i, j) for i, j in spots]
    for p in _stays.scatter(SPOTS, block, 5, 1.0, 0.9):
        spot(a, p, 0.15)
    for p in _stays.scatter(SPOTS - len(STRANGERS) - 2, [*block, (8.0, 6.3), (8.6, 6.3), (7.4, 6.3), (7.3, 5.2), (6.7, 4.6)], 14, 1.0, 1.0):
        spot(b, p, 0.15)
