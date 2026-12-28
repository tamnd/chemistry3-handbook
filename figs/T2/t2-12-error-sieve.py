"""T2, Chapter 12, fig:mbr-error-sieve. The wrong picture of a sieve and the model of a skin in which water dissolves."""

import math

from _t2 import FILL, MARK, RIGHT, WATER, WRONG, cross, hatch, hook, page, words
from _t2_12 import SALT, drop

from chb.figlib import FULL, figure


@figure("t2-12-error-sieve", size=(FULL, 2.8), kind="drawing",
        alt="Left, with a cross: a wall with narrow holes, and a salt ion that is larger than the holes. Right, with a hook: an ion "
            "with a ring of water molecules in front of a skin without holes. Single water molecules are inside the skin.")
def views(c):
    page(c, FULL, 2.8)
    words(c, 3.2, 6.6, "a wall with holes")
    words(c, 9.9, 6.6, "a skin without holes")
    cross(c, 0.8, 6.6)
    hook(c, 7.2, 6.6)
    for y in (1.3, 2.35, 3.4, 4.45, 5.5):
        hatch(c, 3.2, y - 0.38, 4.0, y + 0.38, step=0.16)
    for x, y in ((1.7, 2.9), (1.7, 4.9)):
        c.circle((x, y), 0.36, fill=SALT, color=SALT, width=0.5, layer=MARK)
        c.arrow((x + 0.5, y), (x + 1.35, y), color=SALT, width=1.3)
    for y in (1.82, 3.92):
        for x in (2.2, 3.6, 4.7):
            drop(c, x, y, r=0.11)
        c.arrow((4.95, y), (5.7, y), color=WATER, width=1.2)
    hatch(c, 10.0, 0.95, 11.2, 5.9, step=0.2)
    for x, y in ((8.4, 2.3), (8.4, 4.6)):
        c.circle((x, y), 0.2, fill=SALT, color=SALT, width=0.5, layer=MARK)
        for i in range(6):
            a = math.radians(60 * i + 15)
            drop(c, x + 0.45 * math.cos(a), y + 0.45 * math.sin(a), r=0.14)
    for x, y in ((10.3, 1.5), (10.8, 2.5), (10.4, 3.45), (10.85, 4.4), (10.45, 5.3)):
        c.circle((x, y), 0.2, fill="white", color=None, width=0, layer=FILL)
        drop(c, x, y, r=0.14)
    c.arrow((9.2, 3.45), (9.9, 3.45), color=WATER, width=1.2)
    c.arrow((11.35, 3.45), (12.3, 3.45), color=WATER, width=1.2)
    words(c, 3.2, 0.4, "wrong: salt is too large", colour=WRONG)
    words(c, 9.9, 0.4, "water dissolves in it, salt hardly", colour=RIGHT)
