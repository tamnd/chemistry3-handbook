"""B1, Chapter 10, fig:swe-open-end. Maltose with its open form, and sucrose, which cannot open."""

import numpy as np
from _b1 import page
from _b1_10 import ALPHA, CENTRE, GREY, Flat, Open, group, heading, pair, say, tie
from chb.figlib import FULL, figure

H = 3.3


@figure("b1-10-open-end-or-not", size=(FULL, H), kind="structure",
        alt="Above, maltose in two forms, with arrows in both directions between them. Its first ring is only a box with the word glucose. On the left the second ring is closed, and its carbon 1 has the ring oxygen atom and an OH group, with a green disc. On the right the ring has opened, and the same carbon atom is now an aldehyde group with C=O and H. Below, sucrose. Both special carbon atoms have a green disc, and both hold the link. The words beside it say: no free end, nothing opens.")
def f(c):
    page(c, FULL, H)
    heading(c, 0.2, 7.9, "maltose", pos="right")

    def link(corner):
        o = corner + np.array([-0.55, -0.62])
        group(c, o, "O", colour=ALPHA)
        tie(c, corner, o, ALPHA, 1.4)
        tie(c, o - (0.55, 0), o, ALPHA, 1.4)
        c.rounded_rect(o[0] - 1.95, o[1] - 0.27, o[0] - 0.55, o[1] + 0.27, 0.08, color=GREY, width=0.8)
        say(c, o[0] - 1.25, o[1], "glucose")

    a = Flat(c, 4.2, 6.1, size=1.0, leave=[(4, "down")])
    link(a[4])
    c.path([(6.05, 6.2), (6.95, 6.2)], color="ink", width=0.9, arrow="->")
    c.path([(6.95, 6.0), (6.05, 6.0)], color="ink", width=0.9, arrow="->")
    b = Open(c, 10.6, 6.1, 1.0, numbers=())
    link(b[4])
    say(c, 5.4, 4.45, "the free end", CENTRE)
    say(c, 12.3, 5.1, "an aldehyde", CENTRE)
    c.segment((0.2, 3.95), (13.26, 3.95), color="light", width=0.8)
    heading(c, 0.2, 3.5, "sucrose", pos="right")
    pair(c, 3.6, 1.95, "sucrose", size=0.95, gap=1.0, ink=ALPHA)
    say(c, 8.7, 2.35, "both special carbon atoms", CENTRE, "right")
    say(c, 8.7, 1.8, "are in the link: no free end,", "ink", "right")
    say(c, 8.7, 1.25, "and nothing opens", "ink", "right")
