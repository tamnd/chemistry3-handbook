"""P1, Chapter 12, fig:mag-clouds-of-h2. The two clouds of one electron and two nuclei, as dots drawn by chance."""

import numpy as np
from _p1_12 import D, DOWN, UP, dots

from chb.figlib import FULL, figure


@figure("p1-12-clouds-of-h2", size=(FULL, 2.2), kind="orbital",
        alt="Two clouds of 1200 dots round two nuclei, simulated. In the sum the dots surround both nuclei and lie thick "
            "between them. In the difference a free strip, the node, parts a positive half on the left from a negative "
            "half on the right.")
def clouds(c):
    c.fixed = 1.0
    s = 0.0105
    share = {}
    for x0, sign, name in ((0, 1, r"\sigma"), (6.6, -1, r"\sigma^*")):
        pts = dots(D, sign, 1200)
        share[sign] = np.mean([abs(x) < D / 2 for x, _, _ in pts])
        for x, y, w in pts:
            if abs(x) < 290 and abs(y) < 205:
                c.circle((x0 + s * x, s * y), 0.021, n=8, fill=DOWN if w > 0 else UP, color=None)
        for q in (-1, 1):
            c.circle((x0 + q * s * D / 2, 0), 0.07, fill="ink", color="white", width=0.6)
        c.label((x0, -2.25), name, pos="below", gap=1, size="large")
    c.segment((6.6, -1.95), (6.6, 1.95), color="muted", width=0.8, dash="dashed")
    c.text((6.6, 1.95), "node", pos="above", gap=2)
    assert abs(share[1] - 0.528) < 0.03 and abs(share[-1] - 0.258) < 0.03, share
