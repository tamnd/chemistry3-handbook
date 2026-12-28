"""M2, Chapter 1, fig:cub-three-lattices. The cubic lattices P, I and F, with the points that are worth more than a corner in colour."""

import itertools

from _m2_01 import FULL, TWO, W, Scene, letter, page, panel, words
from chb.figlib import figure

MORE = {"P": [], "I": [(0.5, 0.5, 0.5)], "F": [tuple(0.5 if k != i else e for k in range(3)) for i in range(3) for e in (0, 1)]}
COUNT = {k: 1 + sum(0.5 if 0 in p or 1 in p else 1 for p in v) for k, v in MORE.items()}
assert COUNT == {"P": 1, "I": 2, "F": 4}


@figure("m2-01-three-cubic-lattices", size=(FULL, 2.2), kind="crystal",
        alt="Three cubes with dark points on the eight corners. P has no other point, I has one more in the centre, and F has one more in the middle of each of the six faces. Below stand 1 point, 2 points and 4 points.")
def f(c):
    page(c, FULL, 2.2)
    w = W / 3
    for i, k in enumerate("PIF"):
        x = w * (i + 0.5)
        panel(c, x - w / 2 + 0.06, 0.1, x + w / 2 - 0.06, 5.45, k=0.95)
        s = Scene(c, (x, 2.95), 2.5, 22, 14)
        s.box()
        for p in itertools.product((0, 1), repeat=3):
            s.point(p, 0.11)
        for p in MORE[k]:
            s.point(p, 0.11, TWO)
        s.paint()
        letter(c, x - w / 2 + 0.4, 5.05, k)
        words(c, x, 0.5, f"{COUNT[k]:.0f} point" + ("s" if COUNT[k] > 1 else ""))
