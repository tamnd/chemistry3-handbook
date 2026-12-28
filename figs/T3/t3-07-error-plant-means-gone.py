"""T3, Chapter 7, fig:cgr-error-plant-means-gone. Two bottles in the ground after 50 years, one from cane and one from oil."""

from _t3 import FILL, MAIN, page, says, tint, words
from _t3_07 import OLD, SOIL, STALK, YOUNG, bottle, math, random

from chb.figlib import FULL, figure


@figure("t3-07-error-plant-means-gone", size=(FULL, 2.9), kind="drawing",
        alt="Two holes in the ground. In each one lies a whole bottle. One is marked from cane, the other one from oil.")
def views(c):
    page(c, FULL, 2.9)
    c.polygon([(0.3, 1.0), (13.1, 1.0), (13.1, 5.0), (0.3, 5.0)], fill=tint(SOIL, 0.72), color=None, layer=FILL)
    c.segment((0.3, 5.0), (13.1, 5.0), color=SOIL, width=1.6)
    rnd = random.Random(11)
    for _ in range(90):
        x, y = rnd.uniform(0.5, 12.9), rnd.uniform(1.15, 4.8)
        if min(math.hypot(x - 3.5, y - 2.9), math.hypot(x - 9.9, y - 2.9)) > 2.0:
            c.circle((x, y), rnd.uniform(0.03, 0.09), fill=tint(SOIL, 0.35), color=None, layer=FILL)
    for x, t, ink in ((3.5, "from cane", YOUNG), (9.9, "from oil", OLD)):
        bottle(c, x, 1.5, 2.9, colour=ink, layer=MAIN)
        words(c, x, 5.45, t, colour=ink)
    for i in range(10):
        x = 0.8 + 1.3 * i
        if min(abs(x - 3.5), abs(x - 9.9)) > 1.2:
            for s in (-0.12, 0, 0.12):
                c.segment((x, 5.0), (x + s, 5.45), color=STALK, width=0.9, layer=FILL)
    words(c, 6.7, 6.8, "50 years later")
    says(c, 13.2, 0.45, "claimed from the chain, not measured")
