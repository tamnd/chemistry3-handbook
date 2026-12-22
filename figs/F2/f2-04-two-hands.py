"""F2, Chapter 4, fig:wei-two-hands. One hand at the tap and one round the neck of the flask."""

import math

from _f2_04 import PUSH, SKIN, WATER, hand, tint

from chb.figlib import WIDE, figure
from chb.figlib import chem as ch


@figure("f2-04-two-hands", size=(WIDE, 3.1), kind="apparatus",
        alt="The lower end of a burette, whose tip reaches into the neck of a conical flask on a white sheet. One hand is at the tap. The other hand holds "
            "the neck of the flask, and a round arrow shows that the flask is swirled.")
def two_hands(c):
    c.view(-21, 19, -3.2, 25.5)
    c.polygon([(-7.5, -0.35), (7.5, -0.35), (7.5, 0), (-7.5, 0)], fill="white", width=0.8)
    f = ch.glass.conical_flask(c, (0, 0), capacity=250, liquid=60, colour=WATER)
    top = f.outline[-1][1]
    r = f.outline[-2][0]
    ch.glass.burette(c, (0, top - 1.2), capacity=8, reading=0.5, length=7, marks=[], colour=WATER)
    hand(c, (1.45, top + 1.7), angle=8, size=3.0)
    y = top - 3.0
    for k in range(3):                                                       # the ends of the fingers, which come round from behind
        c.rounded_rect(r - 0.05, y - 1.0 + 0.95 * k, r + 0.85, y - 0.15 + 0.95 * k, 0.35, fill=tint(SKIN, 0.62), color=SKIN, width=0.9)
    palm = [(-r - 7.6, y - 1.6), (-r - 4.2, y - 1.5), (-r - 1.6, y - 1.7), (-r - 0.05, y - 1.0), (-r - 0.05, y + 0.1), (0.2, y + 0.25), (0.75, y + 0.65),
            (0.55, y + 1.15), (-r - 0.4, y + 1.35), (-r - 2.0, y + 2.0), (-r - 4.4, y + 1.7), (-r - 7.6, y + 1.3)]
    c.path(palm, closed=True, fill=tint(SKIN, 0.62), color=SKIN, width=0.9)
    c.path([(-r - 7.2, y - 2.0), (-r - 9.8, y - 2.0), (-r - 9.8, y + 1.7), (-r - 7.2, y + 1.7)], closed=True, fill="white", width=0.8)
    c.path([(4.2 * math.cos(math.radians(t)), -1.2 + 0.75 * math.sin(math.radians(t))) for t in range(170, 371, 10)], color=PUSH, width=1.3, arrow="->")
    c.text((5.0, -1.7), "swirl", pos="right", color=PUSH, gap=2)
    c.text((9, top + 5.6), "one hand at the tap", gap=0)
    c.text((-12.5, y + 3.6), "one hand at the neck", gap=0)
