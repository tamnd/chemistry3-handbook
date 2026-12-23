"""S13, Chapter 2, fig:foi-most-miss. The atom as the beam sees it, from the front, with the places where 150 particles of
the beam cross it. The places are simulated with a fixed seed."""

import math
import random

from _s13 import ELECTRON, PROTON, page

from chb.figlib import BACK, HALF, figure, tint

rnd = random.Random(12)
HITS = []
while len(HITS) < 150:
    x, y = rnd.uniform(-1, 1), rnd.uniform(-1, 1)
    if x * x + y * y < 1:
        HITS.append((x, y))
assert min(math.hypot(*h) for h in HITS) > 0.03


@figure("s13-02-most-miss", size=(HALF, 2.25), kind="drawing",
        alt="A large pale disk with a small red spot in its middle. 150 small crosses lie all over the disk, and none of them is on "
            "the spot.")
def most_miss(c):
    page(c, HALF, 2.25)
    x0, y0, r = 3.3, 2.85, 2.6
    c.circle((x0, y0), r, fill=tint(ELECTRON, 0.9), color="muted", width=0.6, layer=BACK)
    for x, y in HITS:
        for s in (-1, 1):
            c.segment((x0 + 0.96 * r * x - 0.05, y0 + 0.96 * r * y - 0.05 * s), (x0 + 0.96 * r * x + 0.05, y0 + 0.96 * r * y + 0.05 * s), color="#4B5563", width=0.6)
    c.circle((x0, y0), 0.05, fill=PROTON, color=None)
