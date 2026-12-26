"""T1, Chapter 12, Section 2, for question 1. Ten costs of a small brewery, each on its own card, in no order. The answer is not here."""

import math

from _t1 import WATER, page
from _t1_12 import GAS, GREY, LAND, METAL, house, panel, person, rect, tint, words

from chb.figlib import FULL, figure

H = 2.9
BROWN = "#92400E"


def malt(c, x, y):
    c.path([(x - 0.45, y), (x - 0.5, y + 0.75), (x - 0.25, y + 1.0), (x + 0.25, y + 1.0), (x + 0.5, y + 0.75), (x + 0.45, y)], closed=True, color=BROWN, width=1.0,
           fill=tint(BROWN, 0.75))
    c.segment((x - 0.38, y + 0.86), (x + 0.38, y + 0.86), color=BROWN, width=1.0)


def kettle(c, x, y):
    c.rounded_rect(x - 0.5, y, x + 0.5, y + 0.85, 0.12, color=GREY, width=1.1, fill=tint(METAL, 0.6))
    c.path([(x - 0.5, y + 0.85), (x, y + 1.15), (x + 0.5, y + 0.85)], color=GREY, width=1.1)
    c.segment((x + 0.5, y + 0.15), (x + 0.72, y + 0.15), color=GREY, width=1.8)


def insurance(c, x, y):
    rect(c, x - 0.36, y, x + 0.36, y + 1.05, colour=GREY, fill="white")
    for k in range(4):
        c.segment((x - 0.22, y + 0.85 - 0.18 * k), (x + 0.22, y + 0.85 - 0.18 * k), color=GREY, width=0.7)


def bottles(c, x, y):
    for d in (-0.4, 0, 0.4):
        c.path([(x + d - 0.14, y), (x + d - 0.14, y + 0.6), (x + d - 0.05, y + 0.78), (x + d - 0.05, y + 1.05), (x + d + 0.05, y + 1.05), (x + d + 0.05, y + 0.78),
                (x + d + 0.14, y + 0.6), (x + d + 0.14, y)], closed=True, color=LAND, width=0.9, fill=tint(LAND, 0.7))


def sign(c, x, y):
    c.segment((x - 0.6, y + 0.98), (x + 0.6, y + 0.98), color=GREY, width=1.2)
    for d in (-0.4, 0.4):
        c.segment((x + d, y + 0.98), (x + d, y + 0.78), color=GREY, width=0.8)
    c.rounded_rect(x - 0.58, y + 0.18, x + 0.58, y + 0.78, 0.08, color=BROWN, width=1.0, fill=tint(BROWN, 0.8))
    words(c, x, y + 0.48, "beer", colour=BROWN)


def flame(c, x, y):
    for d, s in ((-0.42, 0.8), (0, 1.1), (0.42, 0.8)):
        up = [(0.19 * s * math.sin(math.pi * t**0.6) * (1 if t < 1 else 0), 0.95 * s * t) for t in (k / 20 for k in range(21))]
        c.path([(x + d - u, y + v) for u, v in up] + [(x + d + u, y + v) for u, v in reversed(up)], closed=True, color=GAS, width=1.0, fill=tint(GAS, 0.7))


def cold(c, x, y):
    rect(c, x - 0.55, y, x + 0.55, y + 1.05, colour=WATER, fill=tint(WATER, 0.85))
    for a in range(3):
        u, v = 0.3 * math.cos(math.radians(60 * a + 30)), 0.3 * math.sin(math.radians(60 * a + 30))
        c.segment((x - u, y + 0.52 - v), (x + u, y + 0.52 + v), color=WATER, width=1.3)


def hops(c, x, y):
    for m in (-0.42, 0.42):
        for row, n in enumerate((1, 2, 3, 2)):
            for k in range(n):
                u, v = x + m + 0.2 * (k - (n - 1) / 2), y + 0.2 * row
                c.path([(u - 0.13, v + 0.3), (u - 0.09, v + 0.1), (u, v), (u + 0.09, v + 0.1), (u + 0.13, v + 0.3)], closed=True, color=LAND, width=0.7, fill=tint(LAND, 0.6))
        c.segment((x + m, y + 0.9), (x, y + 1.15), color=LAND, width=1.3)


CARDS = [("malt", malt), ("the kettle", kettle), ("insurance", insurance), ("bottles", bottles), ("sign over the door", sign), ("gas for boiling", flame),
         ("rent of the rooms", lambda c, x, y: house(c, x, y, 0.85)), ("the cold room", cold), ("wage of the brewer", lambda c, x, y: person(c, x, y, 1.1)),
         ("hops", hops)]


@figure("t1-12-check-once-or-every-year", size=(FULL, H), kind="drawing",
        alt="Ten cards in two rows, each with a small drawing: malt, the kettle, insurance, bottles, the sign over the door, gas for boiling, the rent of the rooms, the cold room, the wage of the brewer, and hops.")
def way(c):
    page(c, FULL, H)
    for k, (name, draw) in enumerate(CARDS):
        x, y = 1.4 + 2.665 * (k % 5), (3.8, 0.12)[k // 5]
        panel(c, x - 1.27, y, x + 1.27, y + 3.4)
        draw(c, x, y + 1.35)
        words(c, x, y + 0.55, name.split(" of the ")[0:1] + ["of the " + name.split(" of the ")[1]] if " of the " in name else
              ["sign over", "the door"] if name.startswith("sign") else ["gas for", "boiling"] if name.startswith("gas") else name, line=0.42)
