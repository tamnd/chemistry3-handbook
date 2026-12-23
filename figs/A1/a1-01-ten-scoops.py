"""A1, Chapter 1, fig:qst-ten-scoops. Ten scoops of 20 beans from a bag with one dark bean in five. Simulated, fixed start."""

import numpy as np
from _a1 import STRUT, page
from _a1_01 import grain

from chb.figlib import FULL, figure

N, P = 20, 0.2
SCOOPS = np.random.default_rng(6).random((10, N)) < P
COUNTS = SCOOPS.sum(axis=1)
assert COUNTS.min() <= 2 and COUNTS.max() >= 6 and len(set(COUNTS)) >= 5, COUNTS


@figure("a1-01-ten-scoops", size=(FULL, 2.35), aspect="auto", kind="particles",
        alt="Ten rows of twenty beans, with the dark ones in blue. The number of dark beans stands at the end of each row and as a bar: "
            + ", ".join(str(n) for n in COUNTS) + ". A dashed line marks the expected number, 4.")
def scoops(c):
    page(c, FULL, 2.35)
    x1, k = 9.6, 0.36
    for i, row in enumerate(SCOOPS):
        y = 5.0 - 0.51 * i
        c.text((0.55, y), STRUT + str(i + 1), color="mutedtext")
        for j, bad in enumerate(row):
            grain(c, 1.3 + 0.375 * j, y, 0.15, bad)
        c.polygon([(x1, y - 0.16), (x1 + k * COUNTS[i], y - 0.16), (x1 + k * COUNTS[i], y + 0.16), (x1, y + 0.16)], fill="#8FA9EE", color="#1D4ED8", width=0.7)
        c.text((x1 + k * COUNTS[i] + 0.12, y), STRUT + str(COUNTS[i]), pos="right")
    c.segment((x1, 0.2), (x1, 5.3), color="ink", width=0.9)
    c.segment((x1 + 4 * k, 0.2), (x1 + 4 * k, 5.3), color="#B45309", width=1.1, dash="dashed")
    c.text((0.55, 5.6), STRUT + "scoop", color="mutedtext")
    c.text((x1 + 4 * k, 5.6), STRUT + "dark beans, 4 expected", color="#B45309")
