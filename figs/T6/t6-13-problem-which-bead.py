"""T6, Chapter 13, problems. The same poison in two beads."""

import math

from _t6 import LINE, STEEL, page, says, tint, words
from _t6_13 import grain

from chb.figlib import BACK, FULL, figure

H = 2.4


@figure("t6-13-problem-which-bead", size=(FULL, H), kind="drawing",
        alt="Two round beads cut in half, each with many small places. In bead G the dead pale places form the outer ring, and all inside are green. In bead H the same number of dead places is spread over the whole bead.")
def draw(c):
    page(c, FULL, H)
    places = [(0.31 * i + (0.155 if j % 2 else 0), 0.27 * j) for j in range(-6, 7) for i in range(-6, 7)]
    places = [(x, y) for x, y in places if math.hypot(x, y) < 1.66]
    ranks = sorted(range(len(places)), key=lambda i: -math.hypot(*places[i]))
    n = sum(math.hypot(x, y) > 1.4 for x, y in places)
    step = len(places) / n
    for x0, name, dead in ((3.4, "bead G", set(ranks[:n])), (9.9, "bead H", {int((k + 0.5) * step) for k in range(n)})):
        c.circle((x0, 3.45), 1.85, fill=tint(STEEL, 0.8), color=LINE, width=1.6, layer=BACK)
        for i, (x, y) in enumerate(places):
            grain(c, x0 + x, 3.45 + y, 0.105, 0.0 if i in dead else 1.0)
        words(c, x0, 5.7, name)
        words(c, x0, 1.1, f"{n} of {len(places)} places are dead")
    says(c, 13.35, 0.2, "invented, not to scale")
