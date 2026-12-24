"""O2, Chapter 11, fig:dzn-map. The ways of Chapters 10 and 11 around the ring of benzene."""

import numpy as np
from _o2 import page
from _o2_11 import CENTRE, GREY, IN, OUT, Ring, arrow, bond, bridge, group, heading, nitro, panel, plus, say, tint

from chb.figlib import FULL, figure

H = 3.6
B = 0.36


@figure("o2-11-map-of-the-ring", size=(FULL, H), aspect="auto", kind="map",
        alt="A map. In the middle stands benzene. Four orange arrows go from it to rings with Br, SO3H, CH3 and COCH3. Blue arrows: from the ring with CH3 to the ring with CO2H, from benzene to cyclohexane, and from a ring with fluorine and a nitro group to the same ring with OCH3 in place of fluorine. "
            "At the right edge stands a diazonium ion with the words Chapter 11, and four blue arrows go from it to rings with OH, X and H and to two rings with N=N between them.")
def ways(c):
    page(c, FULL, H)
    mid = np.array([6.6, 5.6])
    panel(c, 5.95, 4.75, 7.25, 6.45, CENTRE, tint(CENTRE, 0.9), 1.3)
    Ring(c, *mid, 0.45)
    for y, letters in ((8.3, "Br"), (6.6, "SO3H"), (4.7, "CH3"), (2.9, "COCH3")):
        r = Ring(c, 3.0, y, B, turn=-90)
        r.guest(1, letters, OUT, far=1.1)
        arrow(c, (5.85, 5.6 + 0.24 * (y - 5.6)), (4.95 if letters == "SO3H" else 5.1 if letters == "COCH3" else 4.6, y + (0.0 if abs(y - 5.6) < 1.5 else 0.25 * (5.6 - y) / 2.7)), colour=OUT, width=1.5)
    r = Ring(c, 0.5, 4.7, B, turn=-90)
    r.guest(1, "CO2H", IN, far=1.1)
    arrow(c, (2.62, 4.7), (2.12, 4.7), colour=IN, width=1.5)
    Ring(c, 9.3, 8.3, B, ())
    arrow(c, (7.35, 6.2), (8.75, 8.0), colour=IN, width=1.5)
    say(c, 9.85, 8.3, "cyclohexane", pos="right")
    c.polygon([(11.3, 3.3), (13.45, 3.3), (13.45, 6.3), (11.3, 6.3)], color=None, fill=tint(IN, 0.9))
    c.path([(13.45, 6.3), (11.3, 6.3), (11.3, 3.3), (13.45, 3.3)], color=IN, width=1.2)
    say(c, 12.4, 5.9, "Chapter 11", IN)
    q = Ring(c, 12.85, 4.7, B, turn=90)
    n, m = q.out(1, 1.0), q.out(1, 2.2)
    bond(c, q[1], n, first=0, colour=OUT)
    bond(c, n, m, 3, colour=OUT)
    group(c, n, "N", colour=OUT)
    group(c, m, "N", colour=OUT)
    plus(c, n + (0.0, 0.32))
    for k, (y, letters) in enumerate(((6.75, "OH"), (5.65, "X"), (4.55, "H"), (3.3, ""))):
        if letters:
            r = Ring(c, 8.6, y, B, turn=-90)
            r.guest(1, letters, IN, far=1.1)
        else:
            bridge(c, 7.75, y - 0.35, 0.42)
        arrow(c, (11.2, 5.25 - 0.3 * k), (10.25, y - (0.1 if k == 0 else 0)), colour=IN, width=1.5)
    c.segment((0.2, 2.15), (13.2, 2.15), color="light", width=0.8)
    y = 1.2
    for x, letters, colour in ((5.9, "F", OUT), (9.7, "OCH3", IN)):
        r = Ring(c, x, y, 0.42, turn=-90)
        r.guest(1, letters, colour, far=1.1)
        nitro(c, r, 4)
    arrow(c, (7.05, y), (8.2, y), colour=IN, width=1.5)
    say(c, 0.3, 1.7, "orange: Chapter 10", OUT, pos="right")
    say(c, 0.3, 1.1, "blue: this chapter", IN, pos="right")
    say(c, 9.7, 0.4, "a taker stands opposite", GREY)
    heading(c, 6.6, 4.4, "benzene", CENTRE)
