"""P3, Chapter 4, fig:one-check-can-it-turn. Five changes. Which of them can turn round?"""

import math
import random

from _p3_04 import BIG, COLD, GREY, HEAT, LOW, SAND, STOCK, WATER, cup, cylinder, page, say, tint

from chb.figlib import FULL, figure

H = 2.0
assert LOW > 0


def ice_bath(c, x, y):
    c.polygon([(x - 0.95, y), (x + 0.95, y), (x + 0.95, y + 1.35), (x - 0.95, y + 1.35)], fill=tint(WATER, 0.75), color=None)
    c.path([(x - 0.95, y + 1.7), (x - 0.95, y), (x + 0.95, y), (x + 0.95, y + 1.7)], color=STOCK, width=1.4)
    c.polygon([(x - 0.4, y + 0.5), (x + 0.4, y + 0.5), (x + 0.4, y + 1.25), (x - 0.4, y + 1.25)], fill="white", color=COLD, width=1.0)
    say(c, x, y + 0.87, "ice", COLD)


def sand_piston(c, x, y):
    top = cylinder(c, x, y, 1.6, 1.95, 1.0)
    rnd = random.Random(7)
    for k in range(39):
        row, i = divmod(k, 13)
        c.circle((x + (i - 6) * 0.115 + rnd.uniform(-0.02, 0.02), top + 0.07 + row * 0.12), 0.055, color=None, fill=tint(SAND, 0.2))


def soup(c, x, y):
    c.path([(x + 1.0 * math.cos(math.radians(a)), y + 1.05 + 1.0 * math.sin(math.radians(a))) for a in range(180, 361, 6)], closed=True, color=STOCK,
           fill=tint(HEAT, 0.6), width=1.4)
    for k in (-1, 0, 1):
        c.path([(x + k * 0.4 + 0.06 * math.sin(6.28 * i / 14), y + 1.2 + 0.05 * i) for i in range(13)], color=GREY, width=1.0)


def tyre(c, x, y):
    c.circle((x, y + 0.95), 0.92, color=STOCK, fill=tint(STOCK, 0.35), width=1.0)
    c.circle((x, y + 0.95), 0.52, color=STOCK, fill="white", width=1.0)
    for a in (25, 45, 65):
        p = (math.cos(math.radians(a)), math.sin(math.radians(a)))
        c.arrow((x + 0.98 * p[0], y + 0.95 + 0.98 * p[1]), (x + 1.4 * p[0], y + 0.95 + 1.4 * p[1]), color=HEAT, width=1.1)


def sugar(c, x, y):
    cup(c, x - 0.12, y, 1.25, "water", level=0.75, handle=False)
    rnd = random.Random(1)
    for k in range(30):
        row, i = divmod(k, 11)
        c.circle((x - 0.12 + (i - 5) * 0.1 + rnd.uniform(-0.02, 0.02), y + 0.08 + row * 0.1), 0.05, color=GREY, fill="white", width=0.4)


ROWS = ((ice_bath, "bath of 0.1 °C"), (sand_piston, "fine sand"), (soup, "soup in a room"), (tyre, "a tyre bursts"), (sugar, "sugar at the bottom"))


@figure("p3-04-check-can-it-turn", size=(FULL, H), kind="drawing",
        alt="Five drawings with an empty box under each: ice in a bath of 0.1 degrees Celsius, a gas under a piston with fine sand, hot soup in a room, a tyre that "
            "bursts, and sugar at the bottom of a cup of water.")
def turn(c):
    page(c, FULL, H)
    step = BIG / 5
    for k, (draw, words) in enumerate(ROWS):
        x = (k + 0.5) * step
        draw(c, x, 2.2)
        say(c, x, 1.7, words, size="footnotesize")
        c.rounded_rect(x - 1.0, 0.12, x + 1.0, 0.8, 0.08, color=GREY, width=0.8, fill="white")
    say(c, BIG / 2, 1.15, "near a reversible path?", "mutedtext")
