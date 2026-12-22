"""F2, Chapter 10, fig:mel-forms. The same flat molecules in two stackings, and the melt that both give."""

import math
import random

from _f2_10 import CRYSTAL, MELT, oval, tint

from chb.figlib import FULL, figure


@figure("f2-10-two-crystal-forms", size=(FULL, 2.3), panels=3, kind="particles",
        alt="Three pictures of the same oval molecules. In the first all of them lean to the same side, in rows. In the second they lean to the left and to the right from row to row. "
            "In the third they lie in no order.")
def forms(a, b, c):
    for part in (a, b, c):
        part.view(0, 6.4, 0, 5.9)
    for k in range(6):
        for i in range(6 if k % 2 == 0 else 5):
            oval(a, (0.7 + i + (0.5 if k % 2 else 0), 0.6 + 0.92 * k), 40, tint(CRYSTAL, 0.72), CRYSTAL)
    for k in range(6):
        for i in range(6):
            oval(b, (0.7 + i, 0.6 + 0.92 * k), 40 if k % 2 else 140, tint(CRYSTAL, 0.72), CRYSTAL)
    rnd, spots = random.Random(4), []
    for _ in range(400000):
        p = (rnd.uniform(0.6, 5.8), rnd.uniform(0.6, 5.3))
        if all(math.hypot(p[0] - q[0], p[1] - q[1]) > 0.9 for q in spots):
            spots.append(p)
        if len(spots) == 21:
            break
    for p in spots:
        oval(c, p, rnd.uniform(0, 180), tint(MELT, 0.6), MELT)
    a.caption, b.caption, c.caption = "one form", "another form", "the melt of both"
