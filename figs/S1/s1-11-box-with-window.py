"""S1, Chapter 11, fig:new-box-with-window. A box of card with a window of clear plastic. The grandfather pulls the window out."""

import numpy as np
from _s1 import CM, Art, box, ground, hand, page, person, table
from _s1_11 import CARD, CARD_LINE

from chb.figlib import FULL, figure

COLOURS = "real"
CLEAR, CLEAR_LINE = "#D6EEF8", "#4C93B5"


def shine(a, x0, y0, x1, y1):
    for k in (0.25, 0.45):
        a.stroke([(x0 + k * (x1 - x0), y0 + 0.25 * (y1 - y0)), (x0 + (k + 0.3) * (x1 - x0), y0 + 0.8 * (y1 - y0))], "#FFFFFF", 3.0, soft=False)


def windowbox(a, window=True):
    """A box of card, 2 units wide and 3 high, with a hole in its front that the window covers."""
    a.shape(np.array([(1.0, 0), (1.5, 0.3), (1.5, 3.2), (1.0, 3.0)]), "#B8935C", CARD_LINE, 1.2)
    a.shape(np.array([(-1.0, 3.0), (1.0, 3.0), (1.5, 3.2), (-0.5, 3.2)]), "#E7CB98", CARD_LINE, 1.2)
    a.shape(box(-1.0, 0, 1.0, 3.0, 0.02), CARD, CARD_LINE, 1.4)
    a.shape(box(-0.68, 0.95, 0.68, 2.6, 0.12), CLEAR if window else "#6E5230", CLEAR_LINE if window else CARD_LINE, 1.4)
    if window:
        shine(a, -0.68, 0.95, 0.68, 2.6)
    a.stroke([(-0.6, 0.45), (0.6, 0.45)], CARD_LINE, 2.6, soft=False)


@figure("s1-11-box-with-window", size=(FULL, 2.7), kind="story",
        alt="On the left stands a large box of brown card with a clear window in its front. On the right the same box has a dark hole in place of the window, and "
            "the grandfather holds the clear sheet of plastic beside it.")
def box_with_window(c):
    page(c, FULL, 2.7)
    h = CM * 2.7 - 0.05
    ground(c, 0.05, 0.05, 5.3, h)
    ground(c, 5.6, 0.05, 13.4, h)
    a = Art(c)
    a.stroke([(0.5, 0.75), (4.85, 0.75)], "#C9B08A", 1.6, soft=False)
    windowbox(Art(c, (2.45, 0.8), 1.62))
    a.stroke([(5.9, 0.45), (13.1, 0.45)], "#C9B08A", 1.6, soft=False)
    p = person(c, "grandfather", (10.55, 0.5), 0.74, left=(-1.5, 3.1), right=(1.35, 3.5), look=(0.8, -0.5))
    table(c, 6.0, 9.3, 2.5, 0.5, leg=0.45)
    windowbox(Art(c, (7.4, 2.15), 1.05), window=False)
    e = p.T((1.35, 3.5))[0]
    q = Art(c, (e[0] + 0.55, e[1] - 0.6), 1.05)
    s = box(-0.68, 0, 0.68, 1.65, 0.12)
    q.shape(s, CLEAR, CLEAR_LINE, 1.6)
    shine(q, -0.68, 0, 0.68, 1.65)
    hand(p, "grandfather", (1.35, 3.5))
