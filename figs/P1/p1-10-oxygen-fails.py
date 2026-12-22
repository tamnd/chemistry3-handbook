"""P1, Chapter 10, fig:lew-oxygen-fails. The drawing of O2 has only pairs, and liquid oxygen hangs at a magnet."""

import numpy as np
from _p1_10 import MARK, Dots, draw

from chb.figlib import FULL, figure

COLOURS = "real"
O2 = Dots([("O", 0, 0), ("O", 1, 0)], {(0, 1): 2}, [4, 4])
assert O2.electrons == 12 and O2.full and O2.charges == [0, 0]


@figure("p1-10-oxygen-fails", size=(FULL, 1.95), kind="drawing",
        alt="Left: O and O with a double line and two lone pairs on each, all counts full. Right: the two poles of a strong magnet, N "
            "and S, with a pale blue liquid that hangs between them like a bridge and does not fall.")
def fails(c):
    c.fixed = 1.0
    draw(c, O2, (1.6, 0.2), bond=1.05)
    c.text((2.1, -1.35), "on paper: only pairs", pos="center", color=MARK)
    x = 8.8
    for s, w in ((-1, "N"), (1, "S")):
        c.polygon([(x + s * 0.55, -0.55), (x + s * 2.0, -0.8), (x + s * 2.0, 1.1), (x + s * 0.55, 0.85)], fill="#C9CDD3", width=1.1)
        c.text((x + s * 1.4, 0.15), w, pos="center")
    t = np.linspace(-1, 1, 30)
    low = [(x + 0.55 * u, -0.45 - 0.16 * (1 - u * u) * 2) for u in t]
    top = [(x + 0.55 * u, 0.7 - 0.22 * (1 - u * u)) for u in t[::-1]]
    c.polygon(low + top, fill="#BBD9EE", color="#5E93B8", width=0.9)
    c.text((x, -1.35), "in the laboratory: the liquid hangs at the magnet", pos="center", color=MARK)
