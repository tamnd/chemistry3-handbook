"""P7, Chapter 14, fig:abs-water-turns-at-its-skin. A lean of the molecules in the outermost layer."""

import random

from _p7 import WATER, page
from _p7_04 import water
from _p7_14 import say, tint

from chb.figlib import BACK, FULL, figure

LEAN = (-70, -115, 200, -60, -95, -140, -30, -100, -65, 25, -110)


@figure("p7-14-water-turns-at-its-skin", size=(FULL, 2.5), kind="particles",
        alt="Molecules of water in a tinted liquid with empty space above. In the lower rows they point in all directions. In the uppermost row most of them have their hydrogen turned down into the liquid.")
def turns(c):
    page(c, FULL, 2.5)
    rng = random.Random(14)
    c.path([(0.3, 0.3), (9.3, 0.3), (9.3, 4.55), (0.3, 4.55)], closed=True, color=None, fill=tint(WATER, 0.88), layer=BACK)
    for k, a in enumerate(LEAN):
        water(c, 0.75 + 0.81 * k, 4.2 + 0.1 * rng.uniform(-1, 1), a, s=0.42)
    for j in range(4):
        for k in range(11):
            water(c, 0.75 + 0.81 * k + 0.1 * rng.uniform(-1, 1) * (0 < k < 10), 3.3 - 0.83 * j + 0.1 * rng.uniform(-1, 1), rng.uniform(0, 360), s=0.42)
    c.segment((0.3, 4.55), (9.3, 4.55), width=0.7, dash="dashed", color="accent")
    c.segment((0.3, 3.75), (9.3, 3.75), width=0.7, dash="dashed", color="accent")
    say(c, (9.5, 5.4), "empty space")
    say(c, (9.5, 4.15), "the skin: a lean", color="accent")
    say(c, (9.5, 2.3), "inside: every way,")
    say(c, (9.5, 1.85), "and no lean")
