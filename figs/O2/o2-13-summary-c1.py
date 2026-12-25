"""O2, Chapter 13, fig:sug-summary. Carbon 1 open, closed and locked."""

import numpy as np
from _o2_13 import ALPHA, BETA, CENTRE, OUT, Flat, Open, both_ways, group, heading, lock, page, panel, say

from chb.figlib import FULL, figure

H = 2.7


@figure("o2-13-summary-c1", size=(FULL, H), aspect="auto", kind="structure",
        alt="Three fields. Open: a bent chain with a C=O at carbon 1. Closed: a ring with OH at carbon 1, drawn up in blue, and its other place, down, in brown at a dotted line. Locked: a ring with OR at carbon 1 and a closed lock. Between open and closed there are arrows both ways. From locked back to closed there is an arrow with the words acid or enzyme.")
def summary(c):
    page(c, FULL, H)
    for x, words, colour in ((2.0, "open", CENTRE), (6.73, "closed", "ink"), (11.45, "locked", OUT)):
        panel(c, x - 1.95, 1.55, x + 1.95, 6.7)
        heading(c, x, 6.3, words, colour)
    Open(c, 1.75, 4.0, 1.0, numbers=(1,))
    bare = {k: ("", "") for k in (2, 3, 4)}
    r = Flat(c, 6.55, 4.0, "glc", "b", 1.0, change=bare, colours={1: BETA})
    low = r[1] + np.array([0, -0.62])
    group(c, low, "OH", colour=ALPHA)
    c.segment(r[1], low + np.array([0, 0.2]), color=ALPHA, width=1.2, dash="dotted")
    r = Flat(c, 11.15, 4.0, "glc", "b", 1.0, change={**bare, 1: ("OR", "")}, colours={1: OUT})
    lock(c, r[1][0] + 0.45, r[1][1] - 0.1, True)
    say(c, 2.0, 2.0, "a C=O: rare")
    say(c, 6.73, 2.4, "OH up, β", BETA)
    say(c, 6.73, 1.95, "or OH down, α", ALPHA)
    say(c, 11.45, 2.0, "an OR: it stays")
    both_ways(c, 4.36, 4.0, 0.62)
    c.path([(11.45, 1.35), (11.45, 0.75), (6.73, 0.75), (6.73, 1.4)], color="ink", width=0.9, arrow="->")
    say(c, 9.1, 1.05, "with an acid or an enzyme")
    say(c, 0.1, 0.75, "open and closed: in water, by itself", pos="right")
    say(c, 0.1, 0.3, "OH of carbon 2, 3 and 4 left out", "mutedtext", "right")
