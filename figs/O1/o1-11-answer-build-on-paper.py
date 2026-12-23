"""O1, Chapter 11, fig:cjg-answer-build. The scent of the house fly, cut backwards into ethyne and two bromides."""

from _o1 import backward
from _o1_11 import FAR, NEAR, centred, page, words
from _o1_ideas import box

from chb.figlib import FULL, figure

H = 3.3


@figure("o1-11-answer-build-on-paper", size=(FULL, H), aspect="auto", kind="structure",
        alt="Backwards in three steps: (Z)-tricos-9-ene could be made from tricos-9-yne, this from dec-1-yne and 1-bromotridecane, and dec-1-yne from ethyne "
            "and 1-bromooctane.")
def cut(c):
    page(c, FULL, H)
    centred(c, "tricos-9-yne", 6.73, 7.1, bond=0.55)
    words(c, 6.73, 6.0, "tricos-9-yne: 8 + 2 + 13 carbon atoms")
    y = 3.9
    box(c, 2.0, y, 3.4, 1.0, "(Z)-tricos-9-ene")
    backward(c, (3.95, y), 0.9)
    box(c, 6.73, y, 3.2, 1.0, "tricos-9-yne")
    backward(c, (8.55, y), 0.9)
    box(c, 11.4, y, 3.4, 1.35, ["dec-1-yne and", "1-bromotridecane"], NEAR)
    c.path([(11.4, y - 0.85), (11.4, y - 1.45), (10.3, y - 1.45)], color="muted", width=0.6)
    y = 1.2
    box(c, 7.0, y, 3.2, 1.0, "dec-1-yne")
    c.path([(10.3, 2.45), (7.0, 2.45), (7.0, 1.8)], color="muted", width=0.6, arrow="->")
    backward(c, (8.75, y), 0.8)
    box(c, 11.4, y, 3.4, 1.35, ["ethyne and", "1-bromooctane"], FAR)
