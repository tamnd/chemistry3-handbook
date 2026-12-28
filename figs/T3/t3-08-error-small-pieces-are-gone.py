"""T3, Chapter 8, fig:dgr-error-small-pieces-are-gone. A sheet, crumbs and dust with the same mass."""

from _t3 import GREY, MASS, arrow, page, tint, words
from _t3_08 import random

from chb.figlib import FULL, figure


@figure("t3-08-error-small-pieces-are-gone", size=(FULL, 3.0), kind="particles",
        alt="Three pictures joined by arrows. One square sheet, the same sheet broken into 16 crumbs, and 256 grains of dust. Under "
            "each stands: 6 grams.")
def views(c):
    page(c, FULL, 3.0)
    def cut(x, n, side, gap, seed):
        rnd = random.Random(seed)
        s = side / n
        for i in range(n):
            for j in range(n):
                u = x + (i - (n - 1) / 2) * (s + gap) + rnd.uniform(-0.3, 0.3) * gap
                v = 4.3 + (j - (n - 1) / 2) * (s + gap) + rnd.uniform(-0.3, 0.3) * gap
                c.polygon([(u - s / 2, v - s / 2), (u + s / 2, v - s / 2), (u + s / 2, v + s / 2), (u - s / 2, v + s / 2)], fill=tint(MASS, 0.35), color=MASS, width=0.5)
        return n * n * s * s
    areas = [cut(2.1, 1, 2.4, 0, 1), cut(6.6, 4, 2.4, 0.2, 2), cut(11.3, 16, 2.4, 0.075, 3)]
    assert max(areas) - min(areas) < 1e-9
    for x, t in ((2.1, "one sheet"), (6.6, "16 crumbs"), (11.3, "256 grains of dust")):
        words(c, x, 6.95, t)
        words(c, x, 1.55, "6 g", colour=MASS)
    for x in (3.85, 8.55):
        arrow(c, [(x, 4.3), (x + 0.75, 4.3)], colour=GREY, width=1.8)
    words(c, 6.6, 0.6, "nothing has gone away", colour="mutedtext")
