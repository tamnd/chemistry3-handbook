"""T3, Chapter 11, fig:fpr-three-views. A cotton bag: in the hand, inside a thread, and as a number that falls with each use."""

import math

from _t3 import GREY, MASS, page, says, words
from _t3_11 import ONE_COTTON, ONE_THIN, PAPER, bag, graph

from chb.figlib import figure


@figure("t3-11-three-views-a-bag", size=(5.3, 3.4), kind="three-views", aspect="auto",
        alt="Three boxes. You see: a cotton bag with 11 things in it, 183 grams. The particles: long chains side by side, joined by dotted lines, thousands of glucose rings in each chain. The symbols: a curve that falls with the number of trips, from 2 kilograms for 3 trips to 0.15 kilograms for 40 trips, and below it the thin bag with 0.025 kilograms for one trip.")
def fig(c):
    page(c, 5.3, 3.4)
    for x0, x1, t in ((0.2, 3.6, "you see"), (3.85, 7.65, "the particles"), (7.9, 13.25, "the symbols")):
        c.rounded_rect(x0, 1.0, x1, 8.4, 0.15, color=GREY, width=0.8)
        words(c, (x0 + x1) / 2, 8.02, t)
    bag(c, 1.9, 5.0, 1.75, colour=PAPER, k=0.6, width=1.6)
    words(c, 1.9, 4.6, ["183 g,", "11 things"])
    words(c, 1.9, 2.0, ["one trip", "from the shop"], colour="mutedtext")
    for r in range(4):
        y = 6.9 - 1.05 * r
        for k in range(5):
            x = 4.35 + 0.7 * k
            c.polygon([(x + 0.24 * math.cos(math.radians(60 * j)), y + 0.24 * math.sin(math.radians(60 * j))) for j in range(6)], fill=None, color=MASS, width=1.1)
            if k < 4:
                c.segment((x + 0.24, y), (x + 0.46, y), color=MASS, width=1.4)
            if r < 3:
                c.segment((x, y - 0.3), (x, y - 0.75), color=GREY, width=0.8, dash="dotted")
        c.segment((4.35 + 2.8 + 0.24, y), (7.55, y), color=MASS, width=1.4)
        c.segment((3.95, y), (4.11, y), color=MASS, width=1.4)
    words(c, 5.75, 2.0, ["chains of glucose rings,", "side by side"], colour="mutedtext")
    f = graph(c, (9.25, 3.0, 12.9, 6.5), (0, 40), (0, 2.0), [0, 10, 20, 30, 40], [0, 0.5, 1.0, 1.5, 2.0], xname="trips", yname="")
    words(c, 8.25, 7.2, "kg CO$_2$e for one trip", pos="right")
    c.path([f(n, ONE_COTTON / n) for n in [3 + 0.25 * i for i in range(149)]], color=PAPER, width=1.7)
    words(c, *f(14, 1.2), "$I/n$", pos="right", colour=PAPER)
    words(c, 10.6, 1.5, f"thin bag, one trip: {ONE_THIN / 1000:.3f} kg", colour="mutedtext")
    says(c, 13.2, 0.45, "computed from a report of 2011")
