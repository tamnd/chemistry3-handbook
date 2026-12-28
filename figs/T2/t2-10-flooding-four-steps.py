"""T2, Chapter 10, fig:abx-flooding-four-steps. Four towers with the same water and more and more gas."""

from _t2 import BACK, GREY, MARK, WATER, page, words
from _t2_10 import heap, random, rect, shell

from chb.figlib import FULL, figure


@figure("t2-10-flooding-four-steps", size=(FULL, 3.2), kind="drawing",
        alt="Four narrow towers side by side with arrows for the gas that get thicker from left to right. In the first the rings "
            "have a thin skin of water, in the second a thicker one, in the third water stands between the rings, and in the fourth "
            "the tower is full of water with bubbles in it.")
def views(c):
    page(c, FULL, 3.2)
    steps = ((1.2, 1.6, "it runs"), (2.0, 4.2, "the skin grows"), (3.2, 5.4, "water stands"), (4.6, 5.0, "it climbs"))
    for i, (gas, skin, t) in enumerate(steps):
        x = 0.75 + 3.2 * i
        rng = random.Random(12)
        shell(c, x, 1.9, x + 2.2, 7.4)
        if i == 2:
            for y0, y1 in ((2.2, 3.5), (4.6, 5.4)):
                rect(c, x + 0.05, y0, x + 2.15, y1, colour=None, fill=WATER, k=0.5, width=0, layer=BACK)
        if i == 3:
            rect(c, x + 0.05, 2.35, x + 2.15, 6.95, colour=None, fill=WATER, k=0.5, width=0, layer=BACK)
        heap(c, rng, x + 0.08, 2.4, x + 2.12, 6.4, r=0.288, skin=skin)
        if i == 3:
            for _ in range(26):
                c.circle((x + rng.uniform(0.2, 2.0), rng.uniform(2.5, 7.0)), rng.uniform(0.06, 0.12), color=WATER, width=0.7, fill="#FFFFFF", layer=MARK)
        c.arrow((x + 1.1, 1.05), (x + 1.1, 1.95), color=GREY, width=gas)
        words(c, x + 1.1, 7.75, str(i + 1))
        words(c, x + 1.1, 0.6, t)
