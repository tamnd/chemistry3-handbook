"""M1, Chapter 1, fig:btl-chains-lie-in-three-ways. Nine chains of one length: tangled, folded and stretched."""

import numpy as np
from _m1_01 import ONE, THREE, TWO, page, panel, strand, words

from chb.figlib import FULL, figure

LONG = 3.3                                                # cm on the page: every chain in the three panels has this length
COLOURS = (ONE, TWO, THREE)


def tangle(dice):
    """A chain of the length LONG that turns at random and does not touch the frame."""
    while True:
        x, y, a = dice.uniform(1.2, 3.4), dice.uniform(1.6, 3.4), dice.uniform(0, 2 * np.pi)
        out, bend = [(x, y)], 0.0
        for _ in range(80):
            bend = 0.8 * bend + dice.normal(0, 0.17)
            a += bend
            x, y = x + LONG / 80 * np.cos(a), y + LONG / 80 * np.sin(a)
            out.append((x, y))
        if all(0.45 < p < 4.15 and 0.9 < q < 4.15 for p, q in out):
            return out


def folded(x, y, high=0.72, gap=0.13):
    """A chain that goes up and down four times and ends when its length is used up."""
    out, left, k = [(x, y)], LONG, 0
    while left > 1e-9:
        step = min(left, high)
        x0, y0 = out[-1]
        out.append((x0, y0 + (step if k % 2 == 0 else -step)))
        left -= step
        if left > gap:
            out.append((x0 + gap, out[-1][1]))
            left -= gap
        k += 1
    return out


@figure("m1-01-chains-lie-in-three-ways", size=(FULL, 1.75), kind="particles",
        alt="Three panels with nine chains of the same length. Left they are tangled. In the middle each chain goes up and down in folds, side by side. Right they lie stretched beside each other in one direction.")
def three(c):
    page(c, FULL, 1.75)
    for x, t in ((2.3, "tangled"), (6.73, "folded"), (11.15, "stretched")):
        panel(c, x - 2.05, 0.7, x + 2.05, 4.35, k=0.97)
        words(c, x, 0.3, t)
    dice = np.random.default_rng(4)
    for k in range(9):
        colour = COLOURS[k % 3]
        c.path(tangle(dice), color=colour, width=1.2)
        c.path(folded(4.98 + 1.28 * (k % 3), 1.1 + 1.1 * (k // 3)), color=colour, width=1.2)
        strand(c, 9.5, 0.98 + 0.385 * k, LONG, seed=k, wave=0.02, colour=colour, width=1.2)
