"""T1, Chapter 6, Section 6. One sheet of paper on two days, and the second colour beside the first."""

from _t1 import page
from _t1_06 import GREY, WATER, drop, rect, tint, words

from chb.figlib import FULL, figure

H = 2.8
BLUE, RED = "#1F6FB8", "#C2255C"


def leaf(c, x, y, s, colour):
    c.path([(x - 0.9 * s, y), (x - 0.35 * s, y + 0.55 * s), (x + 0.45 * s, y + 0.5 * s), (x + 1.0 * s, y), (x + 0.45 * s, y - 0.5 * s), (x - 0.35 * s, y - 0.55 * s)],
           closed=True, color=colour, width=1.4, fill=tint(colour, 0.45), opacity=0.6)


@figure("t1-06-history-carrier", size=(FULL, H), kind="drawing",
        alt="Three sheets of paper. The first run prints a blue leaf on a dry day. Until the second run the damp air has made the sheet larger, and the blue leaf with it. The second run prints a red leaf of the old size at the old place, and it does not cover the blue one.")
def way(c):
    page(c, FULL, H)
    for k, name in enumerate(("first run, a dry day", "a damp night", "second run")):
        x, w, h = 0.35 + 4.5 * k, 3.1 if k == 0 else 3.65, 3.6 if k == 0 else 4.2
        y = 1.6
        rect(c, x, y, x + w, y + h, width=1.2, fill="white")
        if k:
            rect(c, x, y, x + 3.1, y + 3.6, colour=GREY, width=0.8, dash="dashed")
        s = 1.2 if k == 0 else 1.41
        leaf(c, x + 0.5 * w, y + 0.62 * h, s, BLUE)
        if k == 2:
            leaf(c, x + 0.5 * 3.1, y + 0.62 * 3.6, 1.2, RED)
        words(c, x + w / 2, 6.3, name)
        if k < 2:
            c.path([(x + 3.8, 3.6), (x + 4.3, 3.6)], width=1.3, arrow="->")
    for x, y in ((5.3, 2.1), (6.3, 2.35), (7.3, 2.0), (8.0, 2.4)):
        drop(c, x, y, 0.1)
    words(c, 6.7, 0.95, "the paper takes up water and grows", colour=WATER)
    words(c, 6.7, 0.4, "the growth is drawn much too large", colour="mutedtext")
