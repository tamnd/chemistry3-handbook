"""S1, Chapter 3, fig:fee-nail-mark. A candle with the mark of a nail, and a stone without one, both under a hand lens."""

import numpy as np
from _s1 import MATERIALS, Art, card, lens, oval, page, pattern, thing
from _s1_03 import WAX, candle

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s1-03-nail-mark", size=(FULL, 2.3), kind="drawing",
        alt="Two cards with a hand lens on each. On the left the lens lies over a thick candle that is not lit, and shows a deep mark like a small moon. On the right the lens lies over a stone, and "
            "shows speckles and no mark.")
def nail_mark(c):
    page(c, FULL, 2.3)
    for k, w in enumerate(("a candle", "a stone")):
        x = 0.05 + 6.76 * k
        card(c, x, 0.05, x + 6.6, 5.79, w, fill="#FFF6E3")
        p, r = np.array((x + 3.3, 3.35)), 1.5
        if k == 0:
            candle(Art(c, (x + 3.3, 1.0), 1.8))
        else:
            thing(Art(c, (x + 3.3, 1.0), 2.25), "stone", "stone")
        a = Art(c, p)
        a.shape(oval((0, 0), r, r, n=80), WAX if k == 0 else MATERIALS["stone"][0], None)
        if k == 0:
            for q, col, w0 in (((0, 0), "#A98C4A", 8.0), ((0.0, -0.07), "#E6D29A", 3.0)):
                a.stroke([(q[0] - 0.85, q[1] - 0.15), (q[0] - 0.35, q[1] + 0.25), (q[0] + 0.3, q[1] + 0.27), (q[0] + 0.85, q[1] - 0.05)], col, w0)
        else:
            pattern(a, oval((0, 0), r, r, n=60), "stone", step=2.6)
        lens(c, p, r, handle=-32)
