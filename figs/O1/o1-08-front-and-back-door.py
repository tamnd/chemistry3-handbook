"""O1, Chapter 8, fig:sub-two-doors. The flat cation right after the leaving group has left, and a moment later."""

import numpy as np
from _o1_08 import CENTRE, HAND, IN, OUT, TURNED, arrow, ball, page, tint, words

from chb.figlib import FULL, figure


def flat(c, x, y):
    """The cation seen from its edge: one group up, two groups down, one in front and one behind."""
    for p in ((0, 1.0), (0.2, -0.9), (-0.2, -0.75)):
        c.segment((x, y), (x + p[0], y + p[1]), color="ink", width=1.4)
        ball(c, (x + p[0], y + p[1]), 0.2, "#D1D5DB")
    ball(c, (x, y), 0.27, CENTRE, "$+$")


@figure("o1-08-front-and-back-door", size=(FULL, 2.35), kind="drawing",
        alt="Two pictures of a flat cation seen from its edge. Left: the leaving group still stands close on the right side, so a water molecule comes only from the "
            "left, which gives the turned product. Right: the leaving group is far away behind water, and water comes from both sides, which gives the turned "
            "and the unturned product in equal parts.")
def doors(c):
    page(c, FULL, 2.35)
    c.segment((6.73, 0.2), (6.73, 5.75), color="light", width=0.8)
    for x, title in ((3.3, "right after the bond has opened"), (10.1, "a moment later")):
        words(c, x, 5.55, title)
        flat(c, x, 3.2)
    ball(c, (4.35, 3.2), 0.36, OUT, "$\\mathrm{Cl^-}$")
    ball(c, (1.3, 3.2), 0.34, IN, "$\\mathrm{O}$")
    arrow(c, (1.7, 3.2), (2.9, 3.2), IN, 1.4)
    words(c, 1.3, 1.35, "from behind", TURNED)
    words(c, 1.3, 0.9, "open", TURNED)
    words(c, 4.75, 1.35, "from the front", HAND)
    words(c, 4.75, 0.9, "still covered", HAND)
    for s in (-1, 1):
        ball(c, (10.1 + s * 1.75, 3.2), 0.34, IN, "$\\mathrm{O}$")
        arrow(c, (10.1 + s * 1.35, 3.2), (10.1 + s * 0.42, 3.2), IN, 1.4)
    ball(c, (12.75, 4.55), 0.36, OUT, "$\\mathrm{Cl^-}$")
    words(c, 8.3, 1.35, "from behind", TURNED)
    words(c, 8.3, 0.9, "open", TURNED)
    words(c, 11.9, 1.35, "from the front", HAND)
    words(c, 11.9, 0.9, "open", HAND)
    words(c, 3.3, 0.25, "more turned molecules")
    words(c, 10.1, 0.25, "half and half")
