"""P1, Chapter 13, fig:gas-tips-on-a-ball. The tips of all velocities of one speed lie on a ball; twice the speed, four times the ways."""

import numpy as np
from _p1_13 import AIR, MARK, tint

from chb.figlib import FULL, figure

FEW = 90


def spread(n):
    """n points spread evenly over a ball of radius 1."""
    k = np.arange(n) + 0.5
    z, turn = 1 - 2 * k / n, np.pi * (1 + 5 ** 0.5) * k
    r = np.sqrt(1 - z * z)
    return np.stack([r * np.cos(turn), r * np.sin(turn), z], axis=1)


@figure("p1-13-tips-on-a-ball", size=(FULL, 2.9), panels=2, kind="drawing",
        alt="Two balls with arrows from the middle to the surface. The dots on each ball are the places where the tip of an "
            "arrow may lie, with the same distance between the dots. The second ball has twice the radius and four times "
            "as many dots.")
def tips_on_a_ball(*panels):
    for i, (c, words) in enumerate(zip(panels, ("the speed v", "the speed 2v: four times the ways"), strict=True)):
        c.view(-2.3, 2.3, -2.15, 2.15)
        c.caption = words
        size = 1.0 + i
        c.circle((0, 0), size, fill=tint(AIR, 0.9), color=AIR, width=0.9)
        p = spread(FEW * (1 + 3 * i))
        front = p[p[:, 2] > 0] * size
        assert abs(len(front) / (FEW * (1 + 3 * i)) - 0.5) < 0.01
        for x, y, _ in front:
            c.point((x, y), r=1.0, color=AIR)
        for a in (20, 95, 160, 235, 310):
            k = np.argmin(np.hypot(front[:, 0] - 0.93 * size * np.cos(np.radians(a)), front[:, 1] - 0.93 * size * np.sin(np.radians(a))))
            c.arrow((0, 0), front[k, :2], color=MARK, width=1.4)
        c.point((0, 0), r=1.6, color=MARK)
