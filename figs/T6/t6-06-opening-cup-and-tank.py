"""T6, Chapter 6, fig:rwy-opening-cup-and-tank. A cup, a bath and a tank as large as a room, all with water, and how long each keeps half of its warmth."""

import math

from _t6 import GREY, MADE, page, rect, says, tint, words
from _t6_06 import THROUGH, same

from chb.figlib import FULL, figure


@figure("t6-06-opening-cup-and-tank", size=(FULL, 3.0), kind="drawing",
        alt="Three open vessels with warm water in a row, not to scale. A small cup loses half of its warmth in about one hour. A "
            "bath loses it in about seven hours. A tank as large as a room, much taller than the person who stands beside it, loses "
            "it in about forty hours.")
def views(c):
    page(c, FULL, 3.0)
    half = lambda edge: math.log(2) * 4186 * 1000 * edge / (6 * THROUGH) / 3600
    for x, w, h, name, edge, lines in ((1.5, 0.8, 0.8, "cup", 0.07, "1 hour"), (5.0, 2.5, 1.2, "bath", 0.55, "7 hours"), (10.2, 4.6, 4.0, "tank as large as a room", 3, "40 hours")):
        rect(c, x - w / 2, 1.9, x + w / 2, 1.9 + 0.82 * h, colour=None, width=0, fill=tint(MADE, 0.8))
        c.path([(x - w / 2, 1.9 + h), (x - w / 2, 1.9), (x + w / 2, 1.9), (x + w / 2, 1.9 + h)], color="ink", width=1.8)
        words(c, x, 1.5, name)
        words(c, x, 1.0, lines, colour=MADE)
    same(half(0.07), 0.94, 2)
    same(half(0.55), 7.4, 1)
    same(half(3), 40, 0)
    for k in range(5):
        x = 8.5 + 0.85 * k
        c.path([(x, 6.05), (x + 0.12, 6.3), (x - 0.02, 6.55), (x + 0.1, 6.8)], color=GREY, width=1.0)
    c.path([(1.4, 2.85), (1.5, 3.05), (1.4, 3.25)], color=GREY, width=1.0)
    c.path([(4.6, 3.25), (4.7, 3.5), (4.6, 3.75)], color=GREY, width=1.0)
    c.path([(5.4, 3.25), (5.5, 3.5), (5.4, 3.75)], color=GREY, width=1.0)
    c.circle((7.35, 3.35), 0.17, color="ink", width=1.2)
    c.path([(7.35, 3.18), (7.35, 2.5), (7.2, 1.92)], color="ink", width=1.2)
    c.path([(7.35, 2.5), (7.5, 1.92)], color="ink", width=1.2)
    c.path([(7.12, 2.7), (7.35, 3.0), (7.58, 2.7)], color="ink", width=1.2)
    c.segment((0.4, 1.9), (13.1, 1.9), color="ink", width=0.8)
    words(c, 2.6, 6.6, ["Half of the", "warmth is gone after"], colour="mutedtext")
    says(c, 13.2, 0.35, "computed, a model with a round number for the air, not to scale")
