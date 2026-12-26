"""M1, Chapter 13, fig:hrd-three-views-of-a-cup. A cup of polystyrene as you see it, as chains with rings, and as the repeat unit."""

import math
import random

from _m1_13 import LOOSE, ONE, brackets, chain, coil, cup, molecules, page, panel, tangle, tint, unit, words

from chb.figlib import FULL, figure


def ringed(c, pts, colour=LOOSE):
    """A bent chain with a small ring at each eighth place, to one side or the other by chance."""
    c.path(pts, color=colour, width=1.1)
    dice = random.Random(5)
    for k in range(6, len(pts) - 6, 9):
        (a, b), (p, q) = pts[k - 1], pts[k + 1]
        d = math.hypot(p - a, q - b)
        s = dice.choice((-1, 1)) * 0.2 / d
        x, y = pts[k][0] - s * (q - b), pts[k][1] + s * (p - a)
        c.segment(pts[k], (x, y), color=colour, width=0.8)
        c.polygon([(x + 0.09 * math.cos(math.radians(60 * j)), y + 0.09 * math.sin(math.radians(60 * j))) for j in range(6)], fill=tint(ONE, 0.6), color=ONE, width=0.8)


@figure("m1-13-three-views-of-a-cup", size=(FULL, 2.3), kind="three-views",
        alt="Three panels. Left: a clear yoghurt cup. Middle: a tangle of bent chains with small rings on both sides of each chain. Right: the repeat unit of polystyrene, two carbon atoms between "
            "two brackets with a benzene ring on the second one.")
def views(c):
    page(c, FULL, 2.3)
    for k, t in enumerate(("What you see", "What the particles are", "What the symbols say")):
        x = 0.1 + 4.5 * k
        panel(c, x, 0.2, x + 4.3, 5.0, k=0.97)
        words(c, x + 2.15, 5.4, t)
    cup(c, 2.25, 1.3, 2.4)
    dice = random.Random(3)
    for _ in range(5):
        ringed(c, coil(70, (4.95, 0.55, 8.55, 4.65), dice, step=0.11, turn=0.5))
    unit(c, molecules.structure("structures/styrene.yaml"), (11.2, 1.75), bond=0.75)
