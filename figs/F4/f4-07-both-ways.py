"""F4, Chapter 7, fig:arr-both-ways. One tube at two moments: the numbers stand still, the molecules do not."""

import math

from _f4_arrows import both
from _f4_tags import page, tint

from chb.figlib import FULL, figure
from chb.figlib import chem as ch

H, W = 2.45, 5.6
_n = 0.39
SHAPES = {"N2O4": [("N", -_n, 0), ("N", _n, 0)] + [("O", sx * (_n + 0.40), sy * 0.62) for sx in (-1, 1) for sy in (-1, 1)]}
# (species, x, y, turn), in centimetres from the lower left corner of the box
STAY = [("N2O4", 0.8, 0.8, 20), ("N2O4", 2.7, 0.75, 80), ("N2O4", 4.85, 2.0, 130), ("N2O4", 2.75, 2.5, 45),
        ("NO2", 3.9, 1.05, 60), ("NO2", 0.65, 2.45, 200), ("NO2", 1.75, 1.7, 100), ("NO2", 3.0, 3.85, 10)]
FIRST = [("N2O4", 1.25, 4.0, 10), ("NO2", 4.12, 4.4, 40), ("NO2", 4.95, 3.65, 220)]
SECOND = [("NO2", 0.85, 4.4, 50), ("NO2", 1.65, 3.62, 230), ("N2O4", 4.53, 4.0, 60)]
PALE = [(1.27, 4.0), (4.53, 4.0)]


def count(bodies):
    out = {}
    for s, *_ in bodies:
        out[s] = out.get(s, 0) + 1
    return out


assert count(STAY + FIRST) == count(STAY + SECOND) == {"N2O4": 5, "NO2": 6}


@figure("f4-07-both-ways", size=(FULL, H), aspect="auto", kind="particles",
        alt="Two boxes with a double arrow of two half arrows between them. Both boxes have 5 molecules N2O4 and 6 molecules "
            "NO2. In two pale fields the boxes differ: at the upper left one N2O4 has become two NO2, and at the upper right two "
            "NO2 have become one N2O4.")
def both_ways(c):
    page(c, FULL, H)
    for x, bodies in ((0.1, STAY + FIRST), (2.54 * FULL - 0.1 - W, STAY + SECOND)):
        ch.box(c, x, 1.0, x + W, 6.05)
        for px, py in PALE:
            c.circle((x + px, 1.0 + py), 0.99, color=None, fill=tint("#B45309", 0.86))
        for s, px, py, turn in bodies:
            assert math.hypot(px, py) > 0.5
            ch.molecule(c, (x + px, 1.0 + py), s, r=0.215, turn=turn, shapes=SHAPES)
        ch.key(c, (x + 0.8, 0.42), {"N2O4": 5, "NO2": 6}, r=0.17, step=2.7, count=True, shapes=SHAPES)
    m = 2.54 * FULL / 2
    both(c, (m - 0.75, 3.5), 1.5, width=1.1)
