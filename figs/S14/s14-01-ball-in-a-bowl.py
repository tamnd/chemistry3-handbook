"""S14, Chapter 1, fig:tie-ball-in-a-bowl. What lies low, what must be lifted, and why the ball comes to rest."""

import numpy as np
from _s14_01 import MARK, PUSH, page, panel, tint

from chb.figlib import FULL, figure

BALL = "#B45309"


def bowl(c, x, y, h=1.9, w=1.45):
    """A bowl with its lowest point at (x, y). Gives the height of the wall at a place u beside the middle."""
    def wall(u):
        return h * (u / w) ** 2

    us = np.linspace(-w, w, 41)
    c.path([(x - w, y - 0.12), *[(x + u, y + wall(u)) for u in us], (x + w, y - 0.12)], closed=True, color=None, fill=tint(MARK, 0.86))
    c.path([(x + u, y + wall(u)) for u in us], color=MARK, width=1.6)
    return wall


@figure("s14-01-ball-in-a-bowl", size=(FULL, 1.9), kind="drawing",
        alt="Three bowls. A ball rests at the lowest point. A hand lifts a ball to the rim, with an arrow up. A ball without friction rolls "
            "from rim to rim and never rests.")
def bowls(c):
    page(c, FULL, 1.9)
    r = 0.24
    for k, words in enumerate(("low: it stays", "lifting costs energy", "no friction: it goes on")):
        x = 2.2 + 4.52 * k
        panel(c, x - 2.15, 0.85, x + 2.15, 4.6)
        wall = bowl(c, x, 1.35)
        c.text((x, 0.42), words, pos="center")
        if k == 0:
            c.circle((x, 1.35 + r), r, color=BALL, fill=tint(BALL, 0.45), width=0.9)
        elif k == 1:
            c.circle((x, 1.35 + r), r, color=BALL, width=0.7, dash="dashed")
            c.circle((x, 3.25 + r), r, color=BALL, fill=tint(BALL, 0.45), width=0.9)
            c.arrow((x, 1.35 + 2 * r + 0.05), (x, 3.2), color=PUSH, width=1.6)
        else:
            for u, dash in ((-1.15, "dashed"), (1.05, "solid")):
                c.circle((x + 0.85 * u, 1.35 + wall(u) + 0.12), r, color=BALL, width=0.8, dash=dash, fill=tint(BALL, 0.45) if dash == "solid" else None)
            c.path([(x - 0.62, 2.6), (x, 2.25), (x + 0.55, 2.6)], color="ink", width=1.0, arrow="<->")
