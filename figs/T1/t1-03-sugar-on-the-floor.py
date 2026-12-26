"""T1, Chapter 3, Section 6. The account closes, and the floor tells another story. Our own drawing, no real room."""

import math

from _t1 import FILL, GREY, SUGAR, page, tint, words
from _t1_02 import METAL, card

from chb.figlib import FULL, figure

H = 2.4
assert 700000 / 10000 == 70 and 190 < 70000 / 365 < 192


@figure("t1-03-sugar-on-the-floor", size=(FULL, H), kind="drawing",
        alt="Left: a sheet with the title what the account says. In 700,000 t, out 700,000 t, error 7000 t, and a green tick. Right, with the title what the floor says: a conveyor belt carries sugar, a thin trickle falls from its end past the edge, and a heap of sugar lies on the floor beside it with the words 190 kg a day.")
def way(c):
    page(c, FULL, H)
    card(c, 0.3, 0.3, 5.7, 5.8)
    words(c, 3.0, 5.35, "what the account says")
    for y, a, b in ((4.4, "in", "700,000 t"), (3.7, "out", "700,000 t"), (3.0, "error of the meters", "7000 t")):
        words(c, 0.6, y, a, pos="right")
        words(c, 5.4, y, b, pos="left")
    c.segment((0.6, 2.55), (5.4, 2.55), width=0.9)
    words(c, 0.6, 1.7, ["It closes, within", "the error."], pos="right")
    c.path([(4.2, 1.7), (4.55, 1.25), (5.2, 2.2)], width=2.6, color="#15803D")
    words(c, 9.8, 5.35, "what the floor says")
    c.segment((6.3, 0.6), (13.3, 0.6), width=1.6)
    # the belt with its two rollers and legs
    for x in (6.9, 10.4):
        c.circle((x, 3.2), 0.32, width=1.1, fill=tint(METAL, 0.5))
        c.segment((x, 2.88), (x, 0.6), width=1.4)
    c.segment((6.9, 3.52), (10.4, 3.52), width=1.6)
    c.segment((6.9, 2.88), (10.4, 2.88), width=1.6)
    c.path([(6.9, 3.55), *[(6.9 + 3.2 * k / 30, 3.75 + 0.1 * math.sin(1.3 * k)) for k in range(1, 30)], (10.4, 3.55)], closed=True, color=SUGAR, width=0.8,
           fill=tint(SUGAR, 0.7), layer=FILL)
    # the chute that takes the sugar, and the trickle beside it
    c.path([(10.75, 3.3), (13.2, 2.3), (13.2, 3.1), (11.2, 4.1)], closed=True, width=1.1, fill=tint(GREY, 0.8))
    c.path([(10.3, 2.86), (10.3, 1.35), (10.16, 1.35), (10.16, 2.86)], closed=True, color=None, fill=tint(SUGAR, 0.6), layer=FILL)
    c.path([(8.5 + 3.4 * k / 40, 0.62 + 0.85 * math.exp(-((k - 20) / 9) ** 2)) for k in range(41)], closed=True, color=SUGAR, width=0.9, fill=tint(SUGAR, 0.7), layer=FILL)
    words(c, 12.35, 1.45, "190 kg a day")
    words(c, 8.0, 4.3, "the belt", colour="mutedtext")
    words(c, 12.1, 4.45, "to the sieve", colour="mutedtext")
