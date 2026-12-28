"""T3, Chapter 2, fig:hzx-same-hazard-four-lives. One liquid in a bottle, on a rag, in a river, in a wall."""

import math

from _t3 import BACK, GONE, GREY, WATER, page, tint, words
from _t3_02 import bottle, flame, rect, specks
from chb.figlib import FULL, figure


@figure("t3-02-same-hazard-four-lives", size=(FULL, 2.9), kind="drawing",
        alt="Four pictures side by side, each with the same red square with a flame above it. A closed bottle holds all the dots "
            "inside. A rag in a hand has many dots close around it. A river has a few dots far apart, and a fish among them. A wall"
            " with fresh paint gives dots into a bedroom with a bed.")
def views(c):
    page(c, FULL, 2.9)
    for x, t in ((1.75, "in a bottle"), (5.05, "on a rag"), (8.4, "in a river"), (11.75, "in a wall")):
        flame(c, x, 6.55, 0.5)
        words(c, x, 0.45, t)
    bottle(c, 1.75, 1.2, 1.7, 3.6, level=0.6, label=False)
    specks(c, 1.0, 1.3, 2.5, 3.25, 60, 2, r=0.06)
    hand = [(4.0, 1.2), (4.2, 2.1), (4.0, 2.6), (4.25, 2.75), (4.6, 2.35), (5.9, 2.35), (6.0, 2.1), (5.4, 1.95), (5.3, 1.2)]
    c.path(hand, color="ink", width=1.4)
    c.polygon([(4.45, 2.4), (5.95, 2.42), (6.15, 2.9), (5.6, 3.25), (5.0, 3.05), (4.5, 3.2), (4.2, 2.85)], fill=tint(GREY, 0.75), color=GREY, width=1.0)
    specks(c, 4.3, 2.5, 6.0, 5.6, 48, 5, r=0.06, keep=lambda x, y: y < 3.1 or (y - 3.3 > 0 and (x * 7.3 + y * 3.1) % 1 > (y - 3.3) / 2.6))
    rect(c, 6.95, 1.2, 9.85, 3.6, None, WATER, 0.75, 0, layer=BACK)
    c.path([(6.95 + 0.145 * i, 3.6 + 0.06 * math.sin(i)) for i in range(21)], color=WATER, width=1.2)
    c.polygon([(8.0, 2.2), (8.35, 2.42), (8.8, 2.35), (9.0, 2.2), (8.8, 2.05), (8.35, 1.98)], fill="#FFFFFF", color="ink", width=1.0)
    c.polygon([(8.05, 2.2), (7.75, 2.42), (7.75, 1.98)], fill="#FFFFFF", color="ink", width=1.0)
    c.circle((8.8, 2.24), 0.03, fill="ink", color="ink")
    specks(c, 7.1, 1.35, 9.7, 3.4, 7, 6, r=0.06, apart=9, keep=lambda x, y: not (7.6 < x < 9.15 and 1.85 < y < 2.55))
    rect(c, 10.45, 1.2, 10.75, 5.4, "ink", "#C8A46B", 0.6, 1.0)
    rect(c, 10.75, 1.2, 10.88, 5.4, GONE, GONE, 0.4, 0.6)
    c.path([(11.3, 1.2), (11.3, 2.5)], color="ink", width=1.6)
    rect(c, 11.3, 1.55, 13.1, 1.95, "ink", GREY, 0.8, 1.0)
    c.segment((13.1, 1.2), (13.1, 1.95), color="ink", width=1.6)
    c.circle((11.75, 2.15), 0.18, fill="ink", color="ink")
    c.path([(12.0, 2.08), (12.95, 2.08)], color="ink", width=2.6)
    specks(c, 11.0, 2.6, 13.1, 5.4, 16, 8, r=0.06, apart=4, keep=lambda x, y: (x * 5.7 + y * 3.3) % 1 > (x - 11) / 2.8)
    for x in (3.4, 6.65, 10.15):
        c.segment((x, 0.4), (x, 6.9), color="light", width=0.8)
