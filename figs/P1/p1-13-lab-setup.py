"""P1, Chapter 13, fig:gas-lab-setup. The home lab with books on a syringe: what stands where, and who does what."""

from _p1_13 import AIR, MARK, MERCURY, PUSH
from _p1_13_books import book, clay, room, stand

from chb.figlib import FULL, figure, tint

ML = 10
BOARD = 1.2                                             # cm, the thickness of the flat board on the table


@figure("p1-13-lab-setup", size=(FULL, 3.6), kind="apparatus",
        alt="A syringe stands on its tip in a lump of clay on a flat board. A small board and one book lie on the plunger. A "
            "hand is at each side of the book. An eye looks from the side at the height of the plunger. Above the book is a "
            "cross: no face there. At the right a kitchen scale shows 500 g for the small board and the first book, and three "
            "more books wait.")
def lab_setup(c):
    c.segment((-13, 0), (35, 0), width=1.4, color="muted")
    c.polygon([(-9, 0), (9, 0), (9, BOARD), (-9, BOARD)], fill=tint(MERCURY, 0.6), width=0.9)
    clay(c, 0, BOARD, w=6.0, h=2.2)
    foot = BOARD + 2.25
    top = stand(c, 0, foot, room(0.5))
    c.polygon([(-5, top), (5, top), (5, top + 0.7), (-5, top + 0.7)], fill=tint(PUSH, 0.6), width=0.9)
    book(c, 0, top + 0.7, 14, 1.9, "book")
    for s in (-1, 1):                                   # the two flat hands of the helper
        c.rounded_rect(s * 7.6 - 0.5, top - 0.6, s * 7.6 + 0.5, top + 3.6, 0.5, width=1.0, fill=tint(PUSH, 0.85), color=PUSH)
    c.text((-8.7, top + 2.0), "a hand", color=PUSH, pos="left")
    c.text((-8.7, top + 0.7), "at each side", color=PUSH, pos="left")
    # no face above
    c.segment((-1, top + 4.4), (1, top + 6.4), color=PUSH, width=2.0)
    c.segment((-1, top + 6.4), (1, top + 4.4), color=PUSH, width=2.0)
    c.text((1.8, top + 5.4), "no face above the plunger", pos="right")
    # the eye at the side
    y = foot + room(0.5) * 0.6056
    c.path([(-12.6, y), (-11.6, y + 0.65), (-10.6, y), (-11.6, y - 0.65)], closed=True, smooth=True, width=1.0, fill="white")
    c.circle((-11.45, y), 0.32, color=AIR, fill=AIR)
    c.segment((-10.2, y), (-1.0, y), color=AIR, width=0.8, dash="dashed")
    c.text((-11.6, y - 1.6), "read here", color=AIR, pos="center")
    c.text((3.6, BOARD + 1.4), "clay", pos="right")
    c.text((2.0, foot + 3.0), "air, 10 mL", color=AIR, pos="right")
    c.text((2.0, foot + 1.7), "at the start", color=AIR, pos="right")
    # the scale and the books that wait
    x = 24
    c.polygon([(x - 5, 0), (x + 5, 0), (x + 5, 2.6), (x - 5, 2.6)], fill=tint("ink", 0.86), width=0.9)
    c.rounded_rect(x - 2.4, 0.5, x + 2.4, 2.1, 0.25, width=0.6, fill="white")
    c.text((x, 1.3), "500 g", pos="center", size="footnotesize")
    c.polygon([(x - 5, 2.9), (x + 5, 2.9), (x + 5, 3.6), (x - 5, 3.6)], fill=tint(PUSH, 0.6), width=0.9)
    book(c, x, 3.6, 14, 1.9, "book")
    c.text((x, 6.5), "weigh first: the small board counts", pos="center")
    for i in range(3):
        book(c, x, 11.6 + 2.05 * i, 14, 1.9, "500 g")
    c.segment((x - 9, 11.5), (x + 9, 11.5), width=1.2, color="muted")
    c.text((x, 10.3), "three more for later, one by one", pos="center")
    c.text((x, 18.9), "in all at most 2 kg", color=MARK, pos="center")
