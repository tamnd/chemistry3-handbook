"""T1, Chapter 3, Section 3. The six steps on one card, each with a small picture. Moves in the web version."""

from _t1 import GREY, MASS, arrow, dotted_box, page, tint, words
from _t1_02 import card

from chb.figlib import FULL, figure

H = 3.35


def small(c, x, y, line=False, labels=False):
    """The box with three streams that all pictures share."""
    c.path([(x - 0.6, y - 0.4), (x + 0.6, y - 0.4), (x + 0.6, y + 0.4), (x - 0.6, y + 0.4)], closed=True, width=1.0, fill=tint(GREY, 0.85))
    arrow(c, [(x - 1.7, y), (x - 0.6, y)], width=1.3)
    arrow(c, [(x + 0.6, y), (x + 1.7, y)], width=1.3)
    arrow(c, [(x, y + 0.4), (x, y + 1.05)], width=1.3)
    if line:
        dotted_box(c, x - 0.85, y - 0.62, x + 0.85, y + 0.65, 0.2)
    if labels:
        words(c, x - 1.35, y + 0.35, "15.0")
        words(c, x + 1.3, y + 0.35, "65.0")
        words(c, x + 1.3, y - 0.35, "$m_2$")
        words(c, x + 0.42, y + 0.85, "$m_3$")


@figure("t1-03-six-steps", size=(FULL, H), kind="drawing",
        alt="Six small cards in two rows. 1 Draw: a box with one arrow in and two arrows out. 2 Choose a line: the same box with a closed dotted line round it. 3 Choose a basis: the words 1000 kg in a frame. 4 Write what you know: the box with 15.0 and 65.0 at its arrows and the letters m2 and m3 at what is missing. 5 Count: two empty rings minus two balances is zero. 6 Solve and check: 850.0 in and 850.0 out, with a tick.")
def way(c):
    page(c, FULL, H)
    names = ("1  Draw", "2  Choose a line", "3  Choose a basis", "4  Write what you know", "5  Count", "6  Solve and check")
    for k, name in enumerate(names):
        x0, y0 = 0.15 + 4.45 * (k % 3), 4.35 - 4.2 * (k // 3)
        card(c, x0, y0, x0 + 4.25, y0 + 4.0)
        words(c, x0 + 0.25, y0 + 3.6, name, pos="right")
        x, y = x0 + 2.12, y0 + 1.45
        if k in (0, 1, 3):
            small(c, x, y, k == 1, k == 3)
        if k == 2:
            c.rounded_rect(x - 1.1, y - 0.35, x + 1.1, y + 0.55, 0.12, width=1.4, color=MASS, fill="white")
            words(c, x, y + 0.1, "1000 kg")
            words(c, x, y - 0.85, "at the top of the page", colour="mutedtext")
        if k == 4:
            for i in (0, 1):
                c.circle((x - 1.55 + 0.6 * i, y + 0.95), 0.22, width=1.3, fill="white")
            words(c, x - 0.45, y + 0.95, "two missing", pos="right")
            for i in (0, 1):
                c.path([(x - 1.75 + 0.6 * i, y - 0.05), (x - 1.35 + 0.6 * i, y - 0.05)], width=2.2, color=MASS)
            words(c, x - 0.45, y - 0.05, "two balances", pos="right")
            c.segment((x - 1.8, y - 0.55), (x + 1.8, y - 0.55), width=0.8)
            words(c, x, y - 0.95, "$2-2=0$")
        if k == 5:
            words(c, x, y + 1.15, "the water, not used yet", colour="mutedtext")
            words(c, x - 1.8, y + 0.35, "in", pos="right")
            words(c, x + 0.75, y + 0.35, "850.0 kg", pos="left")
            words(c, x - 1.8, y - 0.35, "out", pos="right")
            words(c, x + 0.75, y - 0.35, "850.0 kg", pos="left")
            c.path([(x + 1.05, y), (x + 1.3, y - 0.35), (x + 1.8, y + 0.5)], width=2.4, color="#15803D")
