"""O1, Chapter 9, fig:eli-summary. The four ways side by side: their hills, and a question in each row."""

import numpy as np
from _o1_09 import CENTRE, GO, IN, page, tint, words

from chb.figlib import FULL, figure

X = (2.75, 5.4, 8.05, 10.7)
W = 2.55
ROWS = (("More partner?", "faster", "faster", "no change", "no change"),
        ("More branches?", "slower", "faster", "faster", "faster"),
        ("Which shape?", "from behind", "H opposite", "any", "any"),
        ("Which H?", "none", "of a neighbour", "none", "of a neighbour"),
        ("You get", "exchange", "alkene", "exchange", "alkene"))


def hills(c, x, y, tops, colour):
    pts = []
    for (a, p), (b, q) in zip(tops, tops[1:], strict=False):
        t = np.linspace(0, 1, 30)
        s = (1 - np.cos(np.pi * t)) / 2
        pts += [(x + a + (b - a) * u, y + p + (q - p) * v) for u, v in zip(t, s, strict=True)]
    c.path(pts, color=colour, width=1.5)


@figure("o1-09-summary-four-ways", size=(FULL, 3.2), kind="drawing",
        alt="A table with four columns. SN2 and E2 have profiles with one hill, SN1 and E1 have two hills with a valley between them, and the first hill is the same for both. More partner: faster, faster, no change, no "
            "change. More branches: slower, faster, faster, faster. Shape: from behind, H opposite, any, any. Which H: none, of a neighbour, none, of a neighbour. Product: exchange, alkene, exchange, alkene.")
def four_ways(c):
    page(c, FULL, 3.2)
    for x, name, colour in zip(X, ("SN2", "E2", "SN1", "E1"), (IN, GO, IN, GO), strict=True):
        c.polygon([(x, 0.15), (x + W, 0.15), (x + W, 7.35), (x, 7.35)], fill=tint(colour, 0.9), color=None)
        words(c, x + W / 2, 7.65, name, colour)
        if x < 6:
            hills(c, x + 0.35, 5.0, ((0, 0.45), (0.3, 0.45), (0.95, 1.5), (1.6, 0), (1.9, 0)), colour)
        else:
            hills(c, x + 0.3, 5.0, ((0, 0.45), (0.2, 0.45), (0.75, 1.75), (1.12, 1.25)), CENTRE)
            hills(c, x + 0.3, 5.0, ((1.12, 1.25), (1.4, 1.42), (1.8, 0), (2.0, 0)), colour)
    words(c, X[0] + W + 0.05, 7.05, "one step, with the partner", "mutedtext")
    words(c, X[2] + W + 0.05, 7.05, "first the group leaves", "mutedtext")
    words(c, 0.2, 6.1, "energy along", "mutedtext", "right")
    words(c, 0.2, 5.65, "the way", "mutedtext", "right")
    for k, row in enumerate(ROWS):
        y = 4.2 - 0.85 * k
        c.segment((0.15, y + 0.43), (13.25, y + 0.43), color=tint("ink", 0.7), width=0.6)
        words(c, 0.2, y, row[0], "mutedtext", "right")
        for x, t in zip(X, row[1:], strict=True):
            words(c, x + W / 2, y, t)
