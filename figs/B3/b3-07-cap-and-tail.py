"""B3, Chapter 7, fig:rnp-cap-tail. The front of a message with its cap, 5' to 5' over three phosphates, and its end with the tail."""

import math

from _b3 import EDGE, RNA, page, tint
from _b3_01 import lines, words
from _b3_07 import BRANCH, bond, phosphate
from chb.figlib import FULL, figure


def sugar(c, x, y, letter, ink, turned=False):
    """A sugar with its base; carbon 5' is above left and carbon 3' below left, or the other way round for the cap."""
    s, r = (-1 if turned else 1), 0.5
    p = [(x + r * math.cos(math.radians(90 - 72 * k)), y + s * r * math.sin(math.radians(90 - 72 * k))) for k in range(5)]
    c.polygon(p, fill=tint(ink, 0.88), color=ink, width=1.3)
    c.circle(p[0], 0.13, fill="white", color=None)
    words(c, *p[0], "O")
    bond(c, p[1], (p[1][0] + 0.45, p[1][1]))
    c.rounded_rect(p[1][0] + 0.45, p[1][1] - 0.3, p[1][0] + 1.05, p[1][1] + 0.3, 0.08, fill=tint(ink, 0.6), color=ink, width=1.0)
    words(c, p[1][0] + 0.75, p[1][1], letter)
    five = (p[4][0] - 0.3, p[4][1] + s * 0.45)
    bond(c, p[4], five)
    return five, p[3], (p[1][0] + 1.05, p[1][1])


@figure("b3-07-cap-and-tail", size=(FULL, 3.55), aspect="auto", kind="structure",
        alt="On the left the cap: a sugar with G that stands upside down, three phosphates in a row, and the first sugar of the message. Both sugars hold the phosphates with their carbon atom 5 prime. On the right the end of the message: sugars with the base A, one below the other, and a free OH group at the last one.")
def cap_and_tail(c):
    page(c, FULL, 3.55)
    words(c, 2.4, 8.6, "the front: a cap")
    f1, t1, b1 = sugar(c, 2.2, 7.1, "G", BRANCH, True)
    f2, t2, _ = sugar(c, 2.2, 2.7, "", RNA)
    x = f1[0] - 0.35
    way = [f1, (x, 5.65), (x, 4.95), (x, 4.25), f2]
    c.path(way, color=EDGE, width=1.3)
    for v in (5.65, 4.95, 4.25):
        phosphate(c, x, v)
    words(c, f1[0] + 0.32, f1[1] - 0.12, "5\u2032", colour="mutedtext")
    words(c, f2[0] + 0.32, f2[1] + 0.12, "5\u2032", colour="mutedtext")
    bond(c, b1, (b1[0] + 0.35, b1[1]))
    words(c, b1[0] + 0.4, b1[1], "$CH_3$", "right")
    lines(c, x + 0.6, 5.16, ("three phosphates,", "from 5\u2032 to 5\u2032"), "right", "mutedtext")
    words(c, 3.55, 2.32, "first letter", "right", "mutedtext")
    c.segment(t2, (t2[0], 1.45), color=EDGE, width=1.3, dash="dashed")
    words(c, t2[0], 1.15, "to the text", colour="mutedtext")
    words(c, 9.7, 8.6, "the end: a tail")
    last = None
    for k, y in enumerate((6.7, 4.7, 2.7)):
        f, t, _ = sugar(c, 9.0, y, "A", "#14532D")
        if last:
            q = ((last[0] + f[0]) / 2 - 0.15, (last[1] + f[1]) / 2)
            bond(c, last, q)
            bond(c, q, f)
            phosphate(c, *q)
        else:
            c.segment(f, (f[0], 7.95), color=EDGE, width=1.3, dash="dashed")
            words(c, f[0] - 0.2, 7.7, "from the text", "left", "mutedtext")
        last = t
    bond(c, last, (last[0] - 0.05, 1.5))
    words(c, last[0] - 0.05, 1.2, "OH")
    words(c, last[0] - 0.35, 1.75, "3\u2032", colour="mutedtext")
    lines(c, 11.0, 4.9, ("about 250", "letters A,", "from no gene"), "right", "mutedtext")
