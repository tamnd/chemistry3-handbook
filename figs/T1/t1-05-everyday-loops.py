"""T1, Chapter 5, Section 1. Four loops from everyday life."""

import math

from _t1 import GONE, MASS, ROUND, WATER, arrow, page, tint, words
from _t1_02 import METAL, card, tap
from _t1_05 import BACK, bottle

from chb.figlib import FULL, figure

H = 3.55


@figure("t1-05-everyday-loops", size=(FULL, H), kind="drawing",
        alt="Four panels. A fountain: water falls into a basin and a pump lifts it again, fresh water comes in, vapour and drops leave. Milk bottles: dairy, house, washing, looked at, and back to the dairy; a cracked bottle is taken out. Scrap paper: mill, shop and house, and back to the mill. A sink full of water with a plate in it: the water stays, and one plate after the other brings its dirt.")
def way(c):
    page(c, FULL, H)
    for x0, y0, t in ((0.15, 4.65, "A fountain"), (6.85, 4.65, "Milk bottles"), (0.15, 0.15, "Scrap paper"), (6.85, 0.15, "The water in the sink")):
        card(c, x0, y0, x0 + 6.45, y0 + 4.2, t)
    # the fountain
    x, y = 3.35, 5.15
    c.path([(x - 1.7, y + 0.75), (x + 1.7, y + 0.75), (x + 1.4, y), (x - 1.4, y)], closed=True, color=None, fill=tint(WATER, 0.7), layer=BACK)
    c.path([(x - 1.8, y + 1.0), (x - 1.4, y), (x + 1.4, y), (x + 1.8, y + 1.0)], width=1.6)
    c.path([(x - 0.12, y), (x - 0.12, y + 1.75), (x + 0.12, y + 1.75), (x + 0.12, y)], width=1.1, fill=tint(METAL, 0.5))
    for s in (-1, 1):
        for w in (0.75, 1.15):
            c.path([(x + s * w * k / 12, y + 1.75 + 2.6 * (k / 12) * (1 - k / 12) - 1.0 * (k / 12) ** 2) for k in range(13)], color=WATER, width=1.4)
    arrow(c, [(x, y + 0.2), (x, y + 1.6)], "round")
    arrow(c, [(0.4, y + 1.35), (1.75, y + 1.35), (1.75, y + 0.95)])
    words(c, 1.05, y + 1.85, ["fresh", "water"], colour=MASS, line=0.36)
    arrow(c, [(4.9, y + 1.75), (5.7, y + 2.35)], "gone")
    words(c, 5.6, y + 1.55, ["vapour", "and drops"], colour=GONE, line=0.36)
    # the bottles
    spots = {"dairy": (8.1, 7.55), "house": (12.05, 7.55), "wash": (12.05, 5.45), "look at": (9.6, 5.45)}
    for k, (a, b) in spots.items():
        c.rounded_rect(a - 0.7, b - 0.3, a + 0.7, b + 0.3, 0.1, width=1.0, fill="white")
        words(c, a, b, k)
    arrow(c, [(8.8, 7.55), (11.35, 7.55)])
    arrow(c, [(12.05, 7.25), (12.05, 5.75)], "round")
    arrow(c, [(11.35, 5.45), (10.3, 5.45)], "round")
    arrow(c, [(8.9, 5.45), (8.1, 5.45), (8.1, 7.25)], "round")
    arrow(c, [(9.6, 5.75), (9.6, 6.35)], "gone")
    words(c, 9.6, 6.65, "cracked ones", colour=GONE)
    bottle(c, 10.75, 6.1, 0.42, 1.05, level=0.6, k=0.85)
    # the paper
    for a, b, t in ((1.3, 2.4, "paper mill"), (5.2, 2.4, "house")):
        c.rounded_rect(a - 0.95, b - 0.35, a + 0.95, b + 0.35, 0.1, width=1.0, fill="white")
        words(c, a, b, t)
    arrow(c, [(2.25, 2.55), (4.25, 2.55)])
    words(c, 3.25, 2.87, "paper")
    arrow(c, [(5.2, 2.05), (5.2, 1.2), (1.3, 1.2), (1.3, 2.05)], "round")
    words(c, 3.25, 0.85, "scrap paper", colour=ROUND)
    arrow(c, [(0.75, 3.5), (0.75, 2.75)])
    words(c, 0.9, 3.4, "new fibres", pos="right", colour=MASS)
    # the sink
    c.path([(8.0, 2.05), (12.0, 2.05), (11.75, 0.75), (8.25, 0.75)], closed=True, color=None, fill=tint(WATER, 0.65), layer=BACK)
    c.path([(7.4, 2.5), (7.95, 2.5), (8.25, 0.7), (9.8, 0.7), (9.8, 0.4), (10.2, 0.4), (10.2, 0.7), (11.75, 0.7), (12.05, 2.5), (12.75, 2.5)], width=1.6)
    c.path([(9.78, 0.72), (10.22, 0.72), (10.16, 0.92), (9.84, 0.92)], closed=True, width=1.0, fill="#1b1b1b")
    c.path([(9.3 + 1.05 * math.cos(t / 20 * math.pi), 1.72 + 0.42 * math.sin(t / 20 * math.pi)) for t in range(41)], closed=True, width=1.2, fill="white")
    c.path([(9.3 + 0.7 * math.cos(t / 20 * math.pi), 1.72 + 0.26 * math.sin(t / 20 * math.pi)) for t in range(41)], closed=True, width=0.7)
    for k in range(16):
        c.circle((8.45 + 0.37 * k * 0.55 + (0.2 if k % 2 else 0), 1.0 + 0.33 * ((k * 7) % 5) / 5), 0.05, color=None, fill="#6B3F1D")
    tap(c, 11.35, 2.75, s=0.62)
    words(c, 9.4, 3.15, "one plate after the other", colour="mutedtext")
    arrow(c, [(9.3, 2.9), (9.3, 2.3)])
