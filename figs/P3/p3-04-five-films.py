"""P3, Chapter 4, fig:one-five-films. Five events that everybody has seen in one direction only."""

import math
import random

from _p3_04 import BIG, GREY, SAND, STOCK, WATER, WORK, cup, page, say, tint

from chb.figlib import FULL, figure

H = 2.75
W, HI = 2.42, 2.35


def lake(c, x, y, after):
    c.polygon([(x + 0.12, y + 0.12), (x + W - 0.12, y + 0.12), (x + W - 0.12, y + 0.75), (x + 0.12, y + 0.75)], fill=tint(WATER, 0.6), color=None)
    c.segment((x + 0.12, y + 0.75), (x + W - 0.12, y + 0.75), color=WATER, width=0.9)
    if after:
        c.circle((x + W / 2, y + 0.42), 0.19, color=STOCK, fill="white")
        for r in (0.45, 0.75):
            c.path([(x + W / 2 + r * math.cos(a / 10), y + 0.76 + 0.09 * math.sin(a / 10)) for a in range(63)], color=WATER, width=0.7)
    else:
        c.circle((x + W / 2, y + 1.75), 0.19, color=STOCK, fill="white")
        c.arrow((x + W / 2, y + 1.45), (x + W / 2, y + 0.95), color=GREY, width=0.9)


def perfume(c, x, y, after):
    rnd = random.Random(4)
    b = x + 0.6
    c.path([(b - 0.32, y + 0.2), (b + 0.32, y + 0.2), (b + 0.32, y + 0.95), (b + 0.12, y + 1.1), (b + 0.12, y + 1.35), (b - 0.12, y + 1.35), (b - 0.12, y + 1.1),
            (b - 0.32, y + 0.95)], closed=True, color=STOCK, fill="white", width=1.0)
    if not after:
        c.polygon([(b - 0.3, y + 0.23), (b + 0.3, y + 0.23), (b + 0.3, y + 0.75), (b - 0.3, y + 0.75)], fill=tint(SAND, 0.45), color=None)
        c.polygon([(b - 0.15, y + 1.35), (b + 0.15, y + 1.35), (b + 0.15, y + 1.58), (b - 0.15, y + 1.58)], fill=GREY, color=None)
        return
    spots = [(b, y + 0.5), (b - 0.15, y + 0.8), (b + 0.05, y + 1.6)]
    while len(spots) < 19:
        p = (x + rnd.uniform(0.2, W - 0.2), y + rnd.uniform(0.2, HI - 0.2))
        if all(math.dist(p, q) > 0.33 for q in spots) and not (abs(p[0] - b) < 0.45 and p[1] < y + 1.5):
            spots.append(p)
    for p in spots:
        c.circle(p, 0.05, color=None, fill=SAND)


def nail(c, x, y, after):
    col = "#9A3412" if after else GREY
    a, b, m = x + 0.35, x + W - 0.3, y + 1.0
    c.polygon([(a, m - 0.3), (a + 0.12, m - 0.3), (a + 0.12, m + 0.3), (a, m + 0.3)], fill=tint(col, 0.35), color=col, width=0.9)
    c.polygon([(a + 0.12, m - 0.11), (b - 0.35, m - 0.11), (b, m), (b - 0.35, m + 0.11), (a + 0.12, m + 0.11)], fill=tint(col, 0.35), color=col, width=0.9)
    if after:
        rnd = random.Random(2)
        for _ in range(26):
            c.circle((rnd.uniform(a + 0.2, b - 0.4), m + rnd.uniform(-0.13, 0.13)), 0.045, color=None, fill=col)


def ball_and_floor(c, x, y, after):
    c.segment((x + 0.15, y + 0.35), (x + W - 0.15, y + 0.35), color=STOCK, width=1.2)
    if after:
        c.circle((x + W / 2, y + 0.58), 0.22, color=WORK, fill=tint(WORK, 0.6))
    else:
        for x1, h in ((0.45, 1.75), (1.2, 1.15), (1.95, 0.75)):
            c.circle((x + x1, y + 0.55 + h - 0.35), 0.22, color=WORK, fill=tint(WORK, 0.6))
        c.path([(x + 0.45 + 0.75 * k / 20, y + 0.6 + 1.35 * abs(math.cos(math.pi * k / 20)) ** 0.8 * (1 - 0.018 * k)) for k in range(21)], color=GREY, width=0.6,
               dash="dashed")


def coffee_cup(c, x, y, after):
    cup(c, x + W / 2 - 0.12, y + 0.3, 0.85, "coffee", warm=0 if after else 3)


@figure("p3-04-five-films", size=(FULL, H), kind="story",
        alt="Five pairs of pictures, the first above the second, with an arrow downward between them. A ball over a lake, then in the water. A closed bottle of "
            "perfume, then an open one with the smell all over the room. A bright nail, then a brown one. A ball that hops, then one that lies still. A hot cup "
            "of coffee, then a cold one.")
def five_films(c):
    page(c, FULL, H)
    step = (BIG - W) / 4
    for k, (draw, first, last) in enumerate(((lake, "ball and lake", "wet and at rest"), (perfume, "in the bottle", "in the room"), (nail, "a nail", "rust"),
                                             (ball_and_floor, "it hops", "it lies still"), (coffee_cup, "hot coffee", "cold coffee"))):
        x = k * step
        for y, after, words in ((3.95, False, first), (0.45, True, last)):
            c.rounded_rect(x, y, x + W, y + HI, 0.08, color=tint(GREY, 0.4), width=0.7)
            draw(c, x, y, after)
            say(c, x + W / 2, y - 0.03, words, "mutedtext", "below", size="footnotesize", gap=1)
        c.arrow((x + W / 2, 3.5), (x + W / 2, 2.86), width=1.6)
