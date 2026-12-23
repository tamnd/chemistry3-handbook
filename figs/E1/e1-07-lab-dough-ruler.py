"""E1, Chapter 7, fig:bak-lab-dough-ruler. How the rise is read: at the glass, from the first mark, and not at the top of the hill."""

import math

from _e1_07 import CRUST, DOUGH, bubbles, page

from chb.figlib import BACK, FILL, WIDE, figure, tint

H = 2.75
FIRST, NOW, FOOT, LEFT, RIGHT = 1.9, 4.3, 0.5, 3.2, 6.6               # cm on the page, 1 cm is 1 cm
MARKS = (0.0, 0.3, 0.9, 1.7, 2.4)                                    # cm above the first mark, an example
assert round(NOW - FIRST, 1) == MARKS[-1]


@figure("e1-07-lab-dough-ruler", size=(WIDE, H), kind="apparatus",
        alt="An open jar with a dough that has a round top. A strip of tape on its left wall has five marks. A ruler beside it has its zero at the first mark. The last mark, "
            "2.4 cm higher, stands where the dough touches the glass, and the top of the hill is higher still.")
def lab_dough_ruler(c):
    page(c, WIDE, H)
    top = [(LEFT + (RIGHT - LEFT) * t / 24, NOW + 0.75 * math.sin(math.pi * t / 24)) for t in range(25)]
    c.path([(LEFT, FOOT), (RIGHT, FOOT), *top[::-1]], closed=True, color=CRUST, width=0.8, fill=tint(DOUGH, 0.62), layer=BACK)
    bubbles(c, lambda p, q, r: LEFT + 0.5 + r < p < RIGHT - r - 0.05 and FOOT + r + 0.06 < q < NOW - r, (LEFT, FOOT, RIGHT, NOW), 60, (0.05, 0.15), 4, colour=CRUST)
    c.path([(LEFT - 0.05, 6.7), (LEFT, 6.6), (LEFT, FOOT), (RIGHT, FOOT), (RIGHT, 6.6), (RIGHT + 0.05, 6.7)], width=1.3)
    c.path([(LEFT + 0.05, FOOT + 0.1), (LEFT + 0.45, FOOT + 0.1), (LEFT + 0.45, 6.4), (LEFT + 0.05, 6.4)], closed=True, color="muted", width=0.5, fill="white", layer=FILL)
    for m in MARKS:
        c.segment((LEFT + 0.05, FIRST + m), (LEFT + 0.45, FIRST + m), color="#BE123C", width=1.3)
    a, b = 1.9, 2.8
    c.path([(a, FIRST - 0.2), (b, FIRST - 0.2), (b, FIRST + 4.3), (a, FIRST + 4.3)], closed=True, color="muted", width=0.8, fill="#F8F4E8", layer=FILL)
    for k in range(41):
        c.segment((b - (0.35 if k % 10 == 0 else 0.25 if k % 5 == 0 else 0.15), FIRST + k / 10), (b, FIRST + k / 10), width=0.5)
        if k % 10 == 0:
            c.text((b - 0.35, FIRST + k / 10), str(k // 10), pos="left", gap=1)
    for m, words in ((0.0, "first mark: 0 cm"), (MARKS[-1], "now: 2.4 cm")):
        c.segment((LEFT + 0.45, FIRST + m), (7.2, FIRST + m), color="#BE123C", width=0.7, dash="dashed")
        c.text((7.2, FIRST + m), words, pos="right", gap=3, color="#BE123C")
    c.segment((4.9, NOW + 0.75), (7.2, NOW + 0.95), color="muted", width=0.7)
    c.text((7.2, NOW + 0.95), "the hill: not here", pos="right", gap=3, color="mutedtext")
    c.text((7.2, 6.35), "no lid", pos="right", gap=3, color="mutedtext")
    c.text((1.7, FIRST + 2.0), "cm", pos="left", gap=1)
