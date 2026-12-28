"""T2, Preface, fig:t2-one-idea-three-times. A syrup, a wall and a layer of water: three things that cross, one slice."""

import math
import random

from _t2 import COLOUR, STILL, SUGAR, WATER, flux, hatch, page, slice_, tint, words

from chb.figlib import FULL, figure

CARDS = [("momentum", "speed", "syrup between two plates"), ("heat", "temperature", "the wall of a house"), ("molecules", "concentration", "sugar and still water")]


@figure("t2-00-one-idea-three-times", size=(FULL, 3.2), kind="drawing",
        alt="Three columns. First, syrup between a plate that moves and one that stands: momentum crosses the syrup. Second, a wall between "
            "a warm room and the cold air outside: heat crosses it. Third, water between sugar and clear water: molecules cross it. Under "
            "each picture stands the same slice, with a sloping line above it, one arrow in and one arrow out. One line stands below all "
            "three: what flows is the push divided by what holds back.")
def views(c):
    page(c, FULL, 3.2)
    for k, (kind, slope, name) in enumerate(CARDS):
        x, ink = 0.62 + 4.4 * k, COLOUR[kind]
        words(c, x + 1.6, 7.8, name)
        low, top, m = 5.75, 7.4, 6.57
        if kind == "momentum":
            c.polygon([(x + 0.3, low), (x + 2.9, low), (x + 2.9, top), (x + 0.3, top)], fill=tint(SUGAR, 0.9), color=None)
            hatch(c, x + 0.02, low, x + 0.3, top)
            hatch(c, x + 2.9, low, x + 3.18, top)
            c.arrow((x - 0.16, low + 0.2), (x - 0.16, top - 0.2), color=STILL, width=1.4)
            for i in range(5):
                a = x + 0.62 + 0.46 * i
                c.arrow((a, low + 0.12), (a, low + 0.12 + 1.3 * (1 - (0.32 + 0.46 * i) / 2.6)), color=SUGAR, width=1.0)
        elif kind == "heat":
            hatch(c, x + 0.95, low, x + 2.25, top)
            words(c, x + 0.42, m + 0.42, "warm")
            words(c, x + 2.8, m + 0.42, "cold")
            flux(c, (x + 0.2, m - 0.2), (x + 3.0, m - 0.2), "heat", width=1.4)
        else:
            c.polygon([(x + 0.95, low), (x + 3.18, low), (x + 3.18, top), (x + 0.95, top)], fill=tint(WATER, 0.88), color=None)
            c.polygon([(x + 0.02, low), (x + 0.95, low), (x + 0.95, top), (x + 0.02, top)], fill=tint(SUGAR, 0.6), color=SUGAR, width=0.8)
            words(c, x + 0.49, m, "sugar")
            dice = random.Random(3)                                     # more dots near the sugar
            for _ in range(48):
                s, t = dice.random(), dice.random()
                c.circle((x + 1.09 + 2.0 * (1 - math.sqrt(1 - 0.96 * s)), low + 0.1 + (top - low - 0.2) * t), 0.045, fill=SUGAR, color=SUGAR, width=0.3)
        slice_(c, x, 1.55, 3.2, 3.2, kind, profile=((0, 1), (1, 0.12)), axis=slope, dx=False)
        words(c, x + 1.6, 1.2, kind, colour=ink)
    c.rounded_rect(1.9, 0.12, 11.56, 0.78, 0.12, color="ink", width=1.0)
    words(c, 6.73, 0.45, "what flows  =  the push, divided by what holds back")
