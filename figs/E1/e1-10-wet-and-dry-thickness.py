"""E1, Chapter 10, fig:glu-wet-and-dry-thickness. The wet film, the dry film and a hair, 400 times as large as they are."""

import random

from _e1_10 import CHAIN, GROUND, WATER, box, page, tint, words

from chb.figlib import FULL, figure

TIMES = 400
WET, DRY, HAIR = 0.10, 0.04, 0.07                         # mm


def cm(mm):
    return mm * TIMES / 10


@figure("e1-10-wet-and-dry-thickness", size=(FULL, 2.55), kind="drawing",
        alt="Two layers on a wall and the round cut of a hair, all at the same scale. The wet film is 0.10 mm high and has small balls in pale blue water. The dry film is 0.04 mm high "
            "and has the same balls close together. The hair is a circle 0.07 mm wide, higher than the dry film and lower than the wet one.")
def layers(c):
    page(c, FULL, 2.55)
    c.fixed = 1.0
    y0, rng = 1.55, random.Random(3)
    for x, h, name in ((0.35, WET, "wet"), (4.75, DRY, "dry")):
        box(c, x, y0 - 0.3, x + 3.2, y0, fill=GROUND, color="#52525B")
        box(c, x, y0, x + 3.2, y0 + cm(h), fill=tint(WATER, 0.8) if h == WET else tint(CHAIN, 0.7), color="ink", width=0.9)
        rows = 8
        for i in range(12):
            for j in range(rows):
                q = (x + 0.2 + 0.254 * i, y0 + cm(h) * (j + 0.5) / rows)
                if h == WET:
                    q = (q[0] + rng.uniform(-0.05, 0.05), q[1] + rng.uniform(-0.12, 0.12))
                c.circle(q, 0.085, color=CHAIN, width=0.5, fill=tint(CHAIN, 0.4))
        c.arrow((x + 3.4, y0), (x + 3.4, y0 + cm(h)), color="ink", width=0.8)
        c.arrow((x + 3.4, y0 + cm(h)), (x + 3.4, y0), color="ink", width=0.8)
        words(c, x + 3.5, y0 + cm(h) / 2, [f"{h:.2f}", "mm"], pos="right", gap=0.38)
        words(c, x + 1.6, 0.75, f"the {name} film")
    x, r = 11.15, cm(HAIR) / 2
    c.circle((x, y0 + r), r, color="#44403C", width=1.2, fill="#A8A29E")
    c.circle((x, y0 + r), 0.35 * r, color=None, fill="#78716C")
    box(c, x - 1.6, y0 - 0.3, x + 1.6, y0, fill=GROUND, color="#52525B")
    words(c, x, y0 + 2 * r + 0.35, "0.07 mm")
    words(c, x, 0.75, "a hair")
