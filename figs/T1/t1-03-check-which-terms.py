"""T1, Chapter 3, Section 1, check question. Four boxes with a named substance."""

from _t1 import GREY, SUGAR, WATER, arrow, dotted_box, page, tint, words
from _t1_03 import pot

from chb.figlib import FULL, figure

H = 2.35


@figure("t1-03-check-which-terms", size=(FULL, H), kind="drawing",
        alt="Four boxes, each with a dotted line round it. A: an open pot in which water boils, with an arrow of steam that leaves through the line; the substance is water. B: a piece of pipe full of water, with an arrow in and an arrow out; the substance is water. C: a candle that burns under a closed glass; the substance is carbon dioxide. D: a closed tin with sugar; the substance is sugar.")
def way(c):
    page(c, FULL, H)
    for k, (name, sub) in enumerate((("A", "water"), ("B", "water"), ("C", "carbon dioxide"), ("D", "sugar"))):
        x = 0.2 + 3.35 * k
        dotted_box(c, x + 0.15, 1.25, x + 2.85, 4.6)
        words(c, x + 0.35, 5.45, name)
        words(c, x + 1.5, 0.75, sub)
    pot(c, 0.95, 1.7, 1.5, 1.3, 0.55)
    for x, y in ((1.2, 1.95), (1.6, 2.1), (2.1, 1.9), (1.9, 2.2)):
        c.circle((x, y), 0.07, color=WATER, width=0.7, fill="white")
    arrow(c, [(1.7, 2.6), (1.7, 5.2)], "mass", colour=WATER, width=1.6)
    words(c, 2.0, 5.2, "steam", pos="right")
    x = 3.55
    c.path([(x + 0.45, 2.5), (x + 2.55, 2.5), (x + 2.55, 3.3), (x + 0.45, 3.3)], closed=True, color=None, fill=tint(WATER, 0.7), layer=0)
    for y in (2.5, 3.3):
        c.segment((x + 0.45, y), (x + 2.55, y), width=1.6)
    arrow(c, [(x - 0.2, 2.9), (x + 0.75, 2.9)], colour=WATER, width=1.6)
    arrow(c, [(x + 2.25, 2.9), (x + 3.15, 2.9)], colour=WATER, width=1.6)
    x = 6.9
    c.path([(x + 0.55, 1.65), (x + 0.55, 3.5), (x + 0.8, 4.1), (x + 2.2, 4.1), (x + 2.45, 3.5), (x + 2.45, 1.65)], closed=True, width=1.2, fill=tint(WATER, 0.95), layer=0)
    c.path([(x + 0.35, 1.65), (x + 2.65, 1.65)], width=2.0)
    c.path([(x + 1.28, 1.7), (x + 1.72, 1.7), (x + 1.72, 2.75), (x + 1.28, 2.75)], closed=True, width=1.0, fill="#F5EFD8")
    c.segment((x + 1.5, 2.75), (x + 1.5, 2.95), width=1.2)
    c.path([(x + 1.5, 2.88), (x + 1.36, 3.12), (x + 1.5, 3.6), (x + 1.64, 3.12)], closed=True, color="#D97706", width=1.0, fill="#FBBF24")
    x = 10.25
    c.path([(x + 0.7, 1.7), (x + 2.3, 1.7), (x + 2.3, 3.6), (x + 0.7, 3.6)], closed=True, width=1.2, fill=tint(GREY, 0.7))
    c.path([(x + 0.6, 3.6), (x + 2.4, 3.6), (x + 2.4, 3.9), (x + 0.6, 3.9)], closed=True, width=1.2, fill=tint(GREY, 0.45))
    c.path([(x + 0.85, 2.3), (x + 2.15, 2.3), (x + 2.15, 3.0), (x + 0.85, 3.0)], closed=True, width=0.7, color=SUGAR, fill="white")
    words(c, x + 1.5, 2.65, "sugar")
