"""S15, Chapter 10, fig:lit-mostly-empty. A slice through a gas, with the size of the dots true to the gaps."""

import math
import random

from _s15 import MARK, page
from _s15_10 import VM, words

from chb.figlib import FULL, figure

GAP = (VM / 1000 / 6.02214076e23) ** (1 / 3) * 1e9        # nm
assert round(GAP, 2) == 3.45 and 1 < 1000 * (0.39 / GAP) ** 3 < 2


@figure("s15-10-mostly-empty", size=(0.95 * FULL, 2.75), kind="particles",
        alt="A wide field with 54 tiny dots, about ten across its width, and white space between them. A mark shows 3.5 nm, the mean distance, and another one 0.4 nm, the size of one molecule.")
def draw(c):
    page(c, 0.95 * FULL, 2.75)
    x0, y0, s = 1.4, 1.15, 1.0                      # one step of 3.45 nm is 1 cm
    c.rounded_rect(x0, y0, x0 + 10 * s, y0 + 5.4 * s, 0.05, width=1.0, fill="white")
    rng, dots = random.Random(11), []
    while len(dots) < 54:
        p = (rng.uniform(0.12, 9.88), rng.uniform(0.12, 5.28))
        if all(math.hypot(p[0] - q[0], p[1] - q[1]) > 0.36 for q in dots):
            dots.append(p)
    r = 0.5 * 0.39 / GAP * s
    for u, v in dots:
        c.circle((x0 + u * s, y0 + v * s), r, color="ink", width=0.4, fill="ink")
    c.path([(x0, 0.75), (x0 + s, 0.75)], width=1.0, color=MARK, arrow="<->")
    words(c, x0 + s + 0.15, 0.75, "3.5 nm: the room of one molecule", pos="right", color=MARK)
    c.circle((8.2, 0.75), r, color="ink", fill="ink", width=0.4)
    words(c, 8.35, 0.75, "0.4 nm: one molecule", pos="right")
