"""T2, Chapter 10, fig:abx-drops-too-small. Two liquids after a gentle and after a wild stirring."""

from _t2 import BACK, FILL, STILL, WATER, page, tint, words
from _t2_10 import random, rect

from chb.figlib import FULL, figure


@figure("t2-10-drops-too-small", size=(FULL, 3.0), kind="drawing",
        alt="Two vessels. In the left one two clear layers lie over each other, with a few large drops at the border. In the right "
            "one hundreds of tiny drops hang everywhere in the water, and no layer forms.")
def views(c):
    page(c, FULL, 3.0)
    rng = random.Random(17)
    for x, t, u in ((1.2, "gentle: large drops", "They rise in minutes and join."), (7.6, "wild: tiny drops", "They hang for days.")):
        rect(c, x, 1.5, x + 4.6, 4.2 if x < 5 else 6.4, colour=None, fill=WATER, k=0.72 if x < 5 else 0.8, width=0, layer=BACK)
        if x < 5:
            rect(c, x, 4.2, x + 4.6, 6.4, colour=None, fill=STILL, k=0.8, width=0, layer=BACK)
            c.segment((x, 4.2), (x + 4.6, 4.2), color=STILL, width=1.2)
            for dx, y, r in ((0.7, 3.7, 0.28), (1.9, 3.85, 0.24), (3.0, 3.6, 0.32), (3.95, 3.85, 0.22), (2.4, 2.6, 0.2)):
                c.circle((x + dx, y), r, color=STILL, width=0.9, fill=tint(STILL, 0.7), layer=FILL)
        else:
            for _ in range(420):
                c.circle((x + rng.uniform(0.06, 4.54), rng.uniform(1.56, 6.34)), 0.045, color=STILL, width=0.3, fill=tint(STILL, 0.45), layer=FILL)
        c.path([(x, 6.8), (x, 1.5), (x + 4.6, 1.5), (x + 4.6, 6.8)], color="ink", width=1.5)
        words(c, x + 2.3, 7.2, t)
        words(c, x + 2.3, 0.9, u)
    words(c, 3.5, 5.4, "solvent", colour=STILL)
    words(c, 3.0, 2.05, "water", colour=WATER)
