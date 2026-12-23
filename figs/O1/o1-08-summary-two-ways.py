"""O1, Chapter 8, fig:sub-summary. The two ways side by side: their hills, and a question for the flask in each row."""

import numpy as np
from _o1_08 import CENTRE, IN, page, tint, words

from chb.figlib import FULL, figure

ROWS = (("In the slow step?", "both partners", "the bromide only"), ("More partner?", "faster", "no change"), ("The hand?", "all turned", "both, a little more turned"),
        ("More branches?", "slower", "faster"), ("More water?", "slower, with a negative partner", "much faster"), ("The skeleton?", "never changes", "can change"))


def hills(c, x, y, tops, colour):
    """A profile from (x, y) to the right: a list of places along the way and heights, joined with smooth steps."""
    pts = []
    for (a, p), (b, q) in zip(tops, tops[1:], strict=False):
        t = np.linspace(0, 1, 30)
        s = (1 - np.cos(np.pi * t)) / 2
        pts += [(x + a + (b - a) * u, y + p + (q - p) * v) for u, v in zip(t, s, strict=True)]
    c.path(pts, color=colour, width=1.5)


@figure("o1-08-summary-two-ways", size=(FULL, 3.4), kind="drawing",
        alt="A table with two columns. SN2, one step, has a profile with one hill. SN1, first out and then in, has a profile with two hills and a valley between them, the first hill being the higher one. Below are six questions. "
            "In the slow step: both partners, or the bromide only. More partner: faster, or no change. The hand: all turned, or both with a little more turned. More branches: slower, or faster. More water: slower "
            "with a negative partner, or much faster. The skeleton: never changes, or can change.")
def two_ways(c):
    page(c, FULL, 3.4)
    c.polygon([(3.1, 0.15), (8.2, 0.15), (8.2, 8.5), (3.1, 8.5)], fill=tint(IN, 0.9), color=None)
    c.polygon([(8.3, 0.15), (13.3, 0.15), (13.3, 8.5), (8.3, 8.5)], fill=tint(CENTRE, 0.88), color=None)
    words(c, 5.65, 8.1, "SN2: in and out at once", IN)
    words(c, 10.8, 8.1, "SN1: first out, then in", CENTRE)
    hills(c, 4.0, 5.75, ((0, 0.35), (0.6, 0.35), (1.65, 1.75), (2.7, 0), (3.3, 0)), IN)
    hills(c, 9.0, 5.75, ((0, 0.35), (0.4, 0.35), (1.35, 1.75), (1.9, 1.25), (2.35, 1.5), (3.2, 0), (3.6, 0)), CENTRE)
    words(c, 0.25, 6.6, "energy along", "mutedtext", "right")
    words(c, 0.25, 6.15, "the way", "mutedtext", "right")
    for k, row in enumerate(ROWS):
        y = 4.9 - 0.85 * k
        c.segment((0.2, y + 0.43), (13.3, y + 0.43), color=tint("ink", 0.7), width=0.6)
        for x, t in zip((0.25, 3.3, 8.5), row, strict=True):
            words(c, x, y, t, "mutedtext" if x < 1 else "ink", "right")
