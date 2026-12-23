"""O1, Chapter 9, fig:eli-wrong-hydrogen. A proton from the carbon atom with bromine (wrong) and one from a neighbour (right)."""

import numpy as np
from _o1 import bent
from _o1_09 import GO, OUT, RIGHT, WRONG, cross, hook, mark, page, words

from chb.figlib import WIDE, figure


@figure("o1-09-error-wrong-hydrogen", size=(WIDE, 1.95), kind="drawing",
        alt="2-Bromopropane two times. Left, with a cross: the hydrogen atom of the carbon atom with bromine is marked, and an arrow from its bond ends at a question mark. Right, with a check mark: a "
            "hydrogen atom of the methyl group beside it is marked, and an arrow from its bond goes to the bond between the two carbon atoms.")
def wrong_hydrogen(c):
    page(c, WIDE, 1.95)
    for x, good in ((1.0, False), (6.6, True)):
        y = 2.7
        a, b, e = np.array([x, y]), np.array([x + 1.35, y]), np.array([x + 2.7, y])
        left = r"\mathrm{H_2C}" if good else r"\mathrm{H_3C}"
        for p, t in ((a, left), (b, r"\mathrm{C}"), (e, r"\mathrm{CH_3}")):
            c.label(p, t, pos="center")
        c.segment(a + [0.36, 0], b - [0.17, 0], color="ink", width=1.1)
        c.segment(b + [0.17, 0], e - [0.33, 0], color="ink", width=1.1)
        br = b + [0, -1.05]
        c.segment(b - [0, 0.2], br + [0, 0.2], color="ink", width=1.1)
        mark(c, br, OUT, 0.28)
        c.label(br, r"\mathrm{Br}", pos="center", color=OUT)
        h1, h2 = b + [0, 1.0], a + [0.1, 1.0]
        c.segment(b + [0, 0.2], h1 - [0, 0.18], color="ink", width=1.1)
        gone = h2 if good else h1
        if good:
            c.segment(a + [0.1, 0.2], h2 - [0, 0.18], color="ink", width=1.1)
        mark(c, gone, GO, 0.25)
        c.label(h1, r"\mathrm{H}", pos="center", color="ink" if good else GO)
        if good:
            c.label(h2, r"\mathrm{H}", pos="center", color=GO)
            bent(c, h2 - [-0.06, 0.55], (a + b) / 2 + [0.12, 0.08], 0.22, RIGHT)
            bent(c, (b + br) / 2 + [0.06, 0.05], br + [0.3, 0.12], 0.25, RIGHT)
        else:
            bent(c, b + [0.06, 0.55], b + [0.95, 0.75], 0.2, WRONG)
            words(c, b[0] + 1.15, y + 0.75, "?", WRONG)
        (hook if good else cross)(c, x + 1.35, 4.5, 0.2)
        words(c, x + 1.35, 0.45, "from a neighbour" if good else "from the same carbon", RIGHT if good else WRONG)
