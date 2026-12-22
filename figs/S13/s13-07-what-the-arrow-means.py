"""S13, Chapter 7, fig:roo-what-the-arrow-means. Up and down are two states, and not two ways to turn."""

import math

from _s13 import ELECTRON, page
from _s13_07 import cross, room

from chb.figlib import FULL, figure


@figure("s13-07-what-the-arrow-means", size=(FULL, 1.25), kind="drawing",
        alt="Left: a box with an arrow up, named one state, and a box with an arrow down, named the other state. Right, with a red cross: a blue ball "
            "with an axis and a bent arrow around it, as if it turned.")
def arrows(c):
    page(c, FULL, 1.25)
    for x, a, words in ((1.0, "u", "one state"), (4.0, "d", "the other state")):
        room(c, x, 1.15, a, 1.35, width=1.2)
        c.text((x + 0.68, 0.72), words, pos="center")
    x, y = 10.4, 1.9
    c.circle((x, y), 0.68, color=ELECTRON, fill=ELECTRON, width=0.5)
    c.segment((x, y - 1.05), (x, y + 1.05), color="ink", width=0.9, layer=1)
    ring = [(x + 1.0 * math.cos(math.radians(t)), y + 0.28 * math.sin(math.radians(t))) for t in range(155, 386, 5)]
    c.path(ring, color="ink", width=1.3, arrow="->", layer=4)
    cross(c, x, y, 0.75, 2.2)
    c.text((x, 0.45), "not a ball that turns", pos="center")
