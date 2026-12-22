"""P1, Chapter 9, fig:bon-cut-the-outer-ions. The smallest cube of salt in two layers, and the share of each ion in it."""

import math

import numpy as np
from _p1_09 import CUBES, MARK

from chb.figlib import WIDE, figure, tint
from chb.figlib import elements as el

R = {"Na": 0.23, "Cl": 0.41}                           # in steps of the crystal, smaller than in salt, so that gaps show
SHARE = {0: "1", 1: "1/2", 2: "1/4", 3: "1/8"}
# The sum of the text, and the cube is neutral.
assert round(6 / 2 - 12 / (4 * math.sqrt(2)) + 8 / (8 * math.sqrt(3)), 3) == round(CUBES[1], 3) == 1.456
assert 1 - 6 / 2 + 12 / 4 - 8 / 8 == 0


def cut(c, x, y, s):
    """The ion s at (x, y): the part inside the square in its colour, the rest as an outline."""
    r, t = R[s], np.linspace(0, 2 * np.pi, 181)
    ring = [(x + r * math.cos(a), y + r * math.sin(a)) for a in t]
    c.path(ring, color="muted", width=0.7, dash="dashed")
    inside = [(min(max(u, -1), 1), min(max(v, -1), 1)) for u, v in ring]
    c.polygon(inside, fill=tint(el.colour(s), 0.35), color="ink", width=0.7)


@figure("p1-09-cut-the-outer-ions", size=(WIDE, 2.5), panels=2, kind="crystal",
        alt="Two square layers of the smallest cube of salt, with nine ions each. Middle layer: a whole ion in the centre "
            "with the share 1, four ions cut in half by the sides with the share one half, four corners with one quarter. "
            "Top layer: the ion in the centre has one half, the four at the sides one quarter, the four corners one eighth.")
def cut_the_outer_ions(*panels):
    for z, (c, words) in enumerate(zip(panels, ("the layer in the middle", "the layer on top"), strict=True)):
        c.caption = words
        c.view(-1.6, 1.6, -1.55, 1.55)
        c.polygon([(-1, -1), (1, -1), (1, 1), (-1, 1)], fill=tint(MARK, 0.92), color="none", width=0)
        for x in (-1, 0, 1):
            for y in (-1, 0, 1):
                n = abs(x) + abs(y) + z
                s = "Cl" if n % 2 else "Na"
                cut(c, x, y, s)
                # A share stands inside a large ion and beside a small one.
                k = (0.85 if x and y else 0.82) if s == "Cl" else (0.70 if x and y else 0.64)
                c.text((k * x, k * y) if y or s == "Cl" or not x else (0.84 * x, -0.33), SHARE[n], pos="center", size="footnotesize")
        c.polygon([(-1, -1), (1, -1), (1, 1), (-1, 1)], fill="none", color=MARK, width=1.3)
