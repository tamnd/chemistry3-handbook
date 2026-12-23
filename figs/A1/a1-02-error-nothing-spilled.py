"""A1, Chapter 2, fig:sep-error-spilled. A clean bench with a funnel and a cup; a lens shows the film that keeps 10 percent of the salt."""

import numpy as np
from _a1_02 import ANALYTE, STRUT, WRONG, brine, cup, funnel, grain, ion, lines, page

from chb.figlib import FULL, figure

H = 2.6
BACK, KEPT = 90, 10
assert BACK + KEPT == 100


@figure("a1-02-error-nothing-spilled", size=(FULL, H), aspect="auto", kind="drawing",
        alt="Left: a dry, clean table with a funnel full of wet sand and a cup of blue salt water below it. No drop lies on the table. Right: a round lens on the sand shows three grains, and between "
            "them a blue film with ions. The cup has 90 percent of the salt, and the film 10 percent.")
def spilled(c):
    page(c, FULL, H)
    c.segment((0.4, 0.85), (6.4, 0.85), color="muted", width=1.2)
    funnel(c, 3.2, 3.3, h=2.5, half=1.6, sand=0.7, film=0.9, seed=2, r=0.12)
    cup(c, 3.2, 0.88, w=2.3, h=1.7, level=0.6, colour=brine(0.8))
    c.text((3.2, 0.4), STRUT + "no drop on the table", color="mutedtext")
    c.text((4.55, 1.45), STRUT + f"{BACK} percent", pos="right", color=ANALYTE)
    x, y, r = 9.2, 3.5, 2.25
    c.circle((3.35, 4.55), 0.28, n=40, fill=None, color="ink", width=1.2)
    c.segment((3.42, 4.82), (x - 0.75, y + r * 0.945), color="ink", width=0.7)
    c.segment((3.42, 4.28), (x - 0.75, y - r * 0.945), color="ink", width=0.7)
    c.circle((x, y), r, n=90, fill=brine(0.6), color="ink", width=1.4)
    rng = np.random.default_rng(12)
    for u, v in ((-1.12, 0.6), (1.12, 0.6), (0.0, -1.18)):
        grain(c, x + u, y + v, 0.95, rng, width=1.0)
    for k, (u, v) in enumerate(((0.0, 0.05), (0.02, 1.2), (-1.35, -0.75), (1.3, -0.8), (0.0, 1.75), (-1.75, -0.35), (1.72, -0.3), (0.0, 0.62))):
        ion(c, x + u, y + v, "+-"[k % 2], r=0.13)
    lines(c, x, 0.55, ("the film between the grains", "is still wet, and it is salt water"), color="mutedtext")
    c.text((x + r + 0.15, y), STRUT + f"{KEPT} percent", pos="right", color=WRONG)
