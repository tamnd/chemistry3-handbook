"""S2, Chapter 7, fig:rai-lid-near. The lid through a lens, three times: many small drops, fewer large ones, one that hangs low."""

import numpy as np
from _s2 import Art, lens, oval, page, strip
from _s2_07 import LID, hang
from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s2-07-lid-near", size=(FULL, 2.3), kind="drawing",
        alt="Three pictures through a hand lens show the lid from the side. One: many small drops hang under it. Two: there are fewer drops, and they "
            "are larger. Three: one large drop hangs low between small ones.")
def lid_near(c):
    page(c, FULL, 2.3)
    bs = strip(c, 3, FULL, 2.3)
    rows = ([(-1.05, 0.13), (-0.72, 0.1), (-0.4, 0.14), (-0.08, 0.11), (0.25, 0.13), (0.58, 0.1), (0.92, 0.14)],
            [(-1.0, 0.24), (-0.35, 0.3), (0.3, 0.2), (0.85, 0.27)], [(-1.05, 0.12), (-0.62, 0.15), (0.05, 0.52), (0.78, 0.14), (1.1, 0.1)])
    for (x0, y0, x1, _), drops in zip(bs, rows, strict=True):
        p = ((x0 + x1) / 2 - 0.1, y0 + 3.15)
        a = Art(c, p, 1.12)
        disc = np.asarray(oval((0, 0), 1.3, 1.3, n=80))
        a.shape(disc, "#FFFFFF", None)
        fill, line = LID["cool"]
        a.shape(np.array([q for q in disc if q[1] >= 0.42]), fill, None)
        a.stroke([(-1.23, 0.42), (1.23, 0.42)], line, 2.0, soft=False)
        for x, r in drops:
            hang(a, x, 0.42, r)
        lens(c, p, 1.3 * 1.12, handle=-62)
