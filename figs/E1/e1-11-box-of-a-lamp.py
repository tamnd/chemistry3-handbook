"""E1, Chapter 11, fig:led-box-of-a-lamp. A box that we made up, with four numbers."""

from _e1 import page
from _e1_11 import box, lamp, words

from chb.figlib import FULL, figure, tint

ROWS = (("1100 lm", "how bright"), ("9 W", "energy in each second"), ("2700 K", "tint: low is warm"), ("15,000 h", "how long it should last"))


@figure("e1-11-box-of-a-lamp", size=(FULL, 2.4), kind="drawing",
        alt="A box with the word example and a drawing of a lamp. On its side are four numbers: 1100 lm, 9 W, 2700 K and 15,000 h. A line goes from each to its "
            "meaning: how bright, energy in each second, tint, how long it should last.")
def label(c):
    page(c, FULL, 2.4)
    box(c, 1.0, 0.6, 4.0, 5.2, fill=tint("#0F766E", 0.85), width=1.0)
    c.path([(4.0, 0.6), (6.9, 0.6), (6.9, 5.2), (4.0, 5.2)], closed=True, color="ink", width=1.0, fill="white")
    c.path([(1.0, 5.2), (1.55, 5.7), (6.35, 5.7), (6.9, 5.2)], closed=True, color="ink", width=1.0, fill=tint("#0F766E", 0.7))
    words(c, 2.5, 4.7, "example")
    lamp(c, 2.5, 2.75, 1.25, on=True)
    for k, (number, what) in enumerate(ROWS):
        y = 4.55 - 1.1 * k
        if k:
            c.segment((4.15, y + 0.55), (6.75, y + 0.55), color="muted", width=0.5)
        c.text((5.45, y), r"\strut " + number, size="large")
        c.segment((7.0, y), (7.9, y), color="muted", width=0.8)
        words(c, 8.0, y, what, pos="right")
