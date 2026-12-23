"""S15, Chapter 6, fig:lou-lab-open-cup. The home lab: an open cup on a pocket scale, and a look from the side."""

import math

from _s15 import MARK, open_cup, page, pocket_scale, spoon

from chb.figlib import FULL, figure, tint


def eye(c, x, y, r=0.55):
    """An eye that looks to the left."""
    up = [(x + r * math.cos(math.radians(a)), y + 0.55 * r * math.sin(math.radians(a))) for a in range(0, 361, 12)]
    c.path(up, closed=True, width=0.9, fill="white")
    c.circle((x - 0.35 * r, y), 0.33 * r, width=0.7, fill=tint("#1D4ED8", 0.4))
    c.circle((x - 0.42 * r, y), 0.14 * r, n=16, color=None, fill="ink")


@figure("s15-06-lab-open-cup", size=(FULL, 2.2), kind="apparatus",
        alt="A wide open cup with vinegar on a pocket scale. A spoon with baking soda is at its rim on the left. Arrows show the gas that runs over the rim. An eye looks from the right side, at the height of the cup and not over it.")
def f(c):
    page(c, FULL, 2.2)
    y = pocket_scale(c, 5.9, 0.35, "118.0 g", 5.2)
    open_cup(c, 5.9, y, 4.6, 2.0, 0.4)
    for k in range(9):
        c.circle((4.3 + 0.4 * k, y + 0.86 + 0.05 * (k % 2)), 0.1 + 0.02 * (k % 3), n=16, width=0.5, fill="white")
    spoon(c, 2.6, 4.45, 2.6)
    c.arrow((3.1, 4.4), (4.6, 3.75), width=1.0)
    c.text((1.35, 5.1), "soda, in small portions", pos="right")
    c.path([(7.4, 2.6), (7.9, 3.55), (8.6, 3.4), (8.95, 2.3), (9.15, 1.4)], color=MARK, width=1.3, arrow="->")
    c.path([(4.4, 2.6), (3.9, 3.5), (3.2, 3.3), (2.85, 2.3), (2.65, 1.4)], color=MARK, width=1.3, arrow="->")
    c.text((1.4, 2.45), "the gas", color=MARK)
    c.text((1.4, 2.0), "runs over", color=MARK)
    c.text((5.9, 4.4), "no lid", color="mutedtext")
    eye(c, 12.3, 2.4)
    c.segment((11.6, 2.4), (9.5, 2.4), color="muted", width=0.8, dash="dashed")
    c.text((11.3, 3.25), "look from the side,")
    c.text((11.3, 1.55), "never from over the cup")
