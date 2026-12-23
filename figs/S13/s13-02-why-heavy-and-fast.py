"""S13, Chapter 2, fig:foi-hidden-thing. Two kinds of balls thrown through a bush with a hidden post."""

import random

from _s13 import page
from _s13_02 import BACKWAY, WAY

from chb.figlib import BACK, FULL, figure, tint

LEAF = "#4D7C0F"


@figure("s13-02-why-heavy-and-fast", size=(FULL, 1.65), panels=2, kind="drawing",
        alt="Two pictures of a bush with a post hidden in it, seen from above. Left, three light balls of wool: the leaves "
            "stop each of them. Right, three heavy balls: two go through on straight lines, and the one that meets the post "
            "comes back.")
def hidden_thing(a, b):
    rnd = random.Random(4)
    leaves = [(rnd.uniform(2.0, 4.6), rnd.uniform(0.35, 3.3), rnd.uniform(0, 1)) for _ in range(150)]
    for c in (a, b):
        c.view(0, 6.6, -0.05, 3.75)
        c.rounded_rect(1.9, 0.25, 4.7, 3.4, 0.5, fill=tint(LEAF, 0.85), color=None, layer=BACK)
        for x, y, t in leaves:
            c.segment((x - 0.09, y - 0.05 + 0.1 * t), (x + 0.09, y + 0.05 - 0.1 * t), color=tint(LEAF, 0.35), width=2.0)
        c.circle((3.4, 1.85), 0.26, fill="#78350F", color="white", width=0.8)
    for y, end in ((3.0, 2.5), (1.85, 2.75), (0.75, 2.35)):
        a.path([(0.3, y), (1.7, y), (end, y - 0.1)], color=WAY, width=1.0)
        a.circle((end + 0.1, y - 0.1), 0.2, fill="#E5E7EB", color="muted", width=0.8)
        a.circle((end + 0.1, y - 0.1), 0.1, fill=None, color="muted", width=0.5)
    for y in (3.0, 0.75):
        b.arrow((0.3, y), (6.3, y), color=WAY, width=1.2)
        b.circle((5.6, y), 0.17, fill="#111827", color="white", width=0.6)
    b.path([(0.3, 1.95), (3.05, 1.95)], color=BACKWAY, width=1.4)
    b.arrow((3.05, 1.95), (0.6, 2.5), color=BACKWAY, width=1.4)
    b.circle((1.1, 2.39), 0.17, fill="#111827", color="white", width=0.6)
    a.caption, b.caption = "balls of wool", "heavy balls"
