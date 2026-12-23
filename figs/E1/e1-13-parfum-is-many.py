"""E1, Chapter 13, fig:cla-parfum-is-many. One word, many substances, and three that have to be named."""

import math

from _e1 import page
from _e1_13 import FRONT, GREY, WARN, note
from _e1_label import pack

from chb.figlib import FULL, figure, tint

NAMED = ("Linalool", "Limonene", "Citral")


@figure("e1-13-parfum-is-many", size=(FULL, 2.6), kind="drawing",
        alt="Left, the end of a list with the words Parfum, Linalool, Limonene, Citral. An arrow goes from the word Parfum to a large bubble with "
            "many small balls. Three of the balls have a red ring and the names Linalool, Limonene and Citral. The others are grey, with no name.")
def scent(c):
    page(c, FULL, 2.6)
    ends = pack(c, 0.3, 1.4, 4.4, 4.0, "end of the list", ("..., Citric Acid,", "Parfum,", "Linalool,", "Limonene, Citral"), FRONT, head="", marks=(1,))
    mid = (8.75, 3.3)
    c.circle(mid, 2.95, color=FRONT, width=1.0, fill=tint(FRONT, 0.93))
    c.arrow((4.8, ends[1][1][1]), (5.95, ends[1][1][1] - 0.15), width=1.2)
    at = [(0, 0)] + [(1.0 * math.cos(a * math.pi / 3 + 0.4), 1.0 * math.sin(a * math.pi / 3 + 0.4)) for a in range(6)]
    at += [(2.1 * math.cos(a * math.pi / 6.5 + 0.1), 2.1 * math.sin(a * math.pi / 6.5 + 0.1)) for a in range(13)]
    rings = {7: "right", 9: "right", 18: "right"}
    names = iter(NAMED)
    places = []
    for k, (dx, dy) in enumerate(at):
        p = (mid[0] + dx, mid[1] + dy)
        if k in rings:
            c.circle(p, 0.27, color=WARN, width=1.8, fill="white")
            c.circle(p, 0.15, color=WARN, width=0.6, fill=tint(WARN, 0.4))
            places.append(p)
        else:
            c.circle(p, 0.2, color=GREY, width=0.8, fill=tint(GREY, 0.55))
    for p, name in zip(sorted(places, key=lambda q: -q[1]), names):
        c.segment((p[0] + 0.3, p[1]), (11.7, p[1]), color=WARN, width=0.8)
        note(c, 11.8, p[1], name, "right", WARN)
