"""P1, Chapter 13, fig:gas-solution-layer. The pushes on one thin layer of grains, and the weight that makes the difference."""

import numpy as np
from _p1_13 import AIR, MARK, PUSH, tint

from chb.figlib import WIDE, figure

HIGH, LOW, UP = 5.0, 2.0, 3.0                          # the glass, the layer from LOW to UP
HALF = 2.2                                             # half of the grains are left after this height


def grains(n=300, seed=4):
    """Places for the grains: the share falls by the same factor in equal steps upward."""
    rng = np.random.default_rng(seed)
    y = -HALF / np.log(2) * np.log(1 - rng.uniform(0, 1, n) * (1 - 0.5 ** (HIGH / HALF)))
    return rng.uniform(0.08, 3.92, n), y * (HIGH - 0.16) / HIGH + 0.08


@figure("p1-13-solution-layer", size=(WIDE, 3.0), kind="drawing",
        alt="A column of water with small grains, many at the bottom and few at the top. A thin layer in it is marked. A long arrow "
            "pushes it up from below, a shorter one pushes it down from above, and a third one down is the weight of "
            "the grains in the layer.")
def solution_layer(c):
    c.polygon([(0, 0), (4, 0), (4, HIGH), (0, HIGH)], fill=tint(AIR, 0.95), color="muted", width=0.8)
    c.polygon([(0, LOW), (4, LOW), (4, UP), (0, UP)], fill=tint(MARK, 0.75), color=MARK, width=0.9)
    for x, y in zip(*grains(), strict=True):
        c.circle((x, y), 0.055, n=12, fill=PUSH if LOW < y < UP else "muted", color="none", width=0)
    c.arrow((-0.35, LOW), (-0.35, UP), both=True, color=MARK, width=1.0)
    c.label((-0.35, (LOW + UP) / 2), "h", pos="left", color=MARK, gap=4)
    c.arrow((4.6, LOW - 1.5), (4.6, LOW - 0.05), color=AIR, width=2.0)
    c.text((4.7, LOW - 0.8), "push from below", pos="right", color=AIR, gap=4)
    c.arrow((4.6, UP + 1.05), (4.6, UP + 0.05), color=AIR, width=2.0)
    c.text((4.7, UP + 0.6), "push from above", pos="right", color=AIR, gap=4)
    c.arrow((4.6, UP - 0.28), (4.6, UP - 0.73), color=PUSH, width=2.0)
    c.text((4.7, (LOW + UP) / 2), "weight of the grains", pos="right", color=PUSH, gap=4)
