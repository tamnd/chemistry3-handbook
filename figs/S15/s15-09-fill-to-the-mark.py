"""S15, Chapter 9, fig:mlr-fill-to-the-mark. Four steps to 250 mL of a solution."""

import math

from _s15 import MARK, page, pocket_scale
from _s15_09 import RING, SALT, WATER, drop, flask, heap, words

from chb.figlib import FULL, figure

MASS = 5.85
assert round(MASS / SALT / 0.250, 3) == 0.400


@figure("s15-09-fill-to-the-mark", size=(FULL, 2.45), kind="drawing",
        alt="Four steps. 1, weigh: a heap of salt on a scale that shows 5.85 g. 2, dissolve: a measuring flask about half full. "
            "3, fill up: drops fall into the flask, and the liquid stands at the ring for 250 mL. 4, mix: the flask has a stopper, and two bent arrows show that it is turned.")
def f(c):
    page(c, FULL, 2.45)
    h, y = 3.9, 1.1
    top = pocket_scale(c, 1.75, y, f"{MASS} g")
    heap(c, 1.75, top, 1.4, 0.5)
    flask(c, 5.15, y, h, 0.36)
    flask(c, 8.4, y, h, RING)
    drop(c, 8.4, y + h + 0.25, 0.13, WATER)
    drop(c, 8.4, y + h - 0.3, 0.1, WATER)
    words(c, 8.8, y + RING * h, "250 mL", pos="right", gap=0)
    flask(c, 11.75, y, h, RING, stopper=True)
    for a, b in ((35, -35), (215, 145)):
        pts = [(11.75 + 1.4 * math.cos(math.radians(a + (b - a) * k / 12)), y + 1.1 + 1.4 * math.sin(math.radians(a + (b - a) * k / 12))) for k in range(13)]
        c.path(pts, color=MARK, width=1.2, arrow="->")
    for x, n, t in ((1.75, 1, "weigh"), (5.15, 2, "dissolve"), (8.4, 3, "fill up"), (11.75, 4, "mix")):
        words(c, x, 0.5, f"{n}. {t}")
