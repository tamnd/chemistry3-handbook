"""P1, Chapter 13, fig:gas-half-pumped. Three drawings of a flask from which half the air is gone. One is right."""

import numpy as np
from _p1_13 import AIR

from chb.figlib import BACK, FULL, figure, tint

W, H, N, R = 9.0, 8.0, 12, 0.3


def places(low, high, seed):
    """N places in the box that keep off each other and off the walls."""
    rng, out = np.random.default_rng(seed), []
    while len(out) < N:
        p = rng.uniform((0.6, low + 0.6), (W - 0.6, high - 0.6))
        if all(np.hypot(*(p - q)) > 1.35 for q in out):
            out.append(p)
    return out


@figure("p1-13-misconception-half-pumped", size=(FULL, 2.0), panels=3, kind="particles",
        alt="Three square flasks with a tap and twelve molecules in each. In (a) all twelve are in the lower half and the "
            "upper half is empty. In (b) they are spread over the whole flask, and the room between them is shaded. In (c) they "
            "are spread over the whole flask, and there is nothing between them.")
def half_pumped(a, b, d):
    for c, low, high, seed, shade in ((a, 0, H / 2 + 0.6, 4, False), (b, 0, H, 11, True), (d, 0, H, 23, False)):
        if shade:
            c.polygon([(0, 0), (W, 0), (W, H), (0, H)], color=None, fill=tint(AIR, 0.75), layer=BACK)
        x = W / 2
        c.path([(x - 0.5, H + 1.3), (x - 0.5, H), (0, H), (0, 0), (W, 0), (W, H), (x + 0.5, H), (x + 0.5, H + 1.3)], width=1.2)
        c.segment((x - 1.1, H + 0.65), (x + 1.1, H + 0.65), width=2.0)
        for p in places(low, high, seed):
            c.circle(tuple(p), R, color=AIR, fill=AIR)
        c.view(-0.5, W + 0.5, -0.4, H + 1.5)
