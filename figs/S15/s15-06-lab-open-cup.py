"""S15, Chapter 6, fig:lou-lab-open-cup. The home lab: an open cup on a pocket scale, and a look from the side."""

import math

from _s15 import MARK, open_cup, page, pocket_scale, spoon

from _s15_06 import way

from chb.figlib import FULL, figure, tint


def eye(c, x, y, r=0.55):
    """An eye that looks to the left."""
    up = [(x + r * math.cos(math.radians(a)), y + 0.55 * r * math.sin(math.radians(a))) for a in range(0, 361, 12)]
    c.path(up, closed=True, width=0.9, fill="white")
    c.circle((x - 0.35 * r, y), 0.33 * r, width=0.7, fill=tint("#1D4ED8", 0.4))
    c.circle((x - 0.42 * r, y), 0.14 * r, n=16, color=None, fill="ink")


@figure("s15-06-lab-open-cup", size=(FULL, 2.2), kind="apparatus",
        alt="A pocket scale at the left, for the weighing before and after. Beside it a wide open cup with vinegar. A spoon with baking soda is over its rim. Arrows show the gas that runs over the rim. An eye looks from the right side, at the height of the cup and not over it.")
def f(c):
    page(c, FULL, 2.2)
    y = 0.6
    c.segment((0.3, y), (13.2, y), color="muted", width=0.8)
    pocket_scale(c, 1.95, y, "0.00 g", 3.0)
    c.text((1.95, 2.35), "weigh before")
    c.text((1.95, 1.9), "and after")
    open_cup(c, 6.9, y, 4.4, 2.1, 0.4)
    for k in range(9):
        c.circle((5.3 + 0.4 * k, y + 0.88 + 0.05 * (k % 2)), 0.1 + 0.02 * (k % 3), n=16, width=0.5, fill="white")
    spoon(c, 4.0, 4.3, 2.4)
    c.arrow((4.55, 4.0), (5.7, 3.2), width=1.0)
    c.text((3.9, 5.1), "soda, in small portions")
    for s in (-1, 1):
        way(c, [(6.9 + s * u, v) for u, v in ((1.5, 2.2), (2.0, 2.95), (2.55, 2.8), (2.85, 1.9), (3.0, 1.0))])
    c.text((9.6, 4.35), "the gas runs over the rim", color=MARK)
    c.segment((9.4, 4.1), (9.2, 3.2), color=MARK, width=0.6)
    eye(c, 12.5, 2.4)
    c.segment((11.8, 2.4), (10.3, 2.4), color="muted", width=0.8, dash="dashed")
    c.text((11.7, 3.2), "look from the side,")
    c.text((11.7, 1.6), "never from over it")
