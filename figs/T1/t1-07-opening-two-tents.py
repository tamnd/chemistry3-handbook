"""T1, Chapter 7, opening. One camping stove with the same cartridge on a warm evening and on a cold morning."""

import math
import random

from _t1 import page, words
from _t1_07 import BACK, GREY, cartridge, rect, tint

from chb.figlib import FULL, figure

H = 3.3
COLOURS = "real"
SCENES = (("a warm evening, 20 °C", "#FBE3C2", "#7FA65A", "#C2572B", 1.0, "#2F6FD0"), ("a cold morning, −10 °C", "#C9D8E8", "#EEF3F8", "#3E6E9E", 0.42, "#E8A020"))


def tongue(c, x, y, s, colour):
    """One tongue of the flame with its foot at (x, y), s cm high at most 0.85."""
    h, w = 0.85 * s, 0.17
    side = [(w * math.sin(math.pi * i / 10) ** 0.8 * (1 - 0.35 * i / 10), h * i / 10) for i in range(11)]
    c.path([(x + a, y + b) for a, b in side] + [(x - a, y + b) for a, b in reversed(side)], closed=True, color=colour, width=0.8, fill=tint(colour, 0.45))


@figure("t1-07-opening-two-tents", size=(FULL, H), kind="drawing",
        alt="Two scenes with the same small stove, which stands on a gas cartridge in the open air. Left a warm evening of 20 degrees Celsius with a low sun: a high blue flame under a pot. Right a cold morning of 10 degrees Celsius below zero with snow on the ground: a small weak flame under the same pot. In both scenes a tent stands far behind the stove.")
def way(c):
    page(c, FULL, H)
    luck = random.Random(4)
    for k, (name, sky, ground, cloth, size, fire) in enumerate(SCENES):
        a = 0.15 + 6.75 * k
        b, horizon = a + 6.45, 3.0
        rect(c, a, horizon, b, 7.7, colour=None, fill=sky, layer=BACK)
        rect(c, a, 0.9, b, horizon, colour=None, fill=ground, layer=BACK)
        # hills far away, then the tent
        c.path([(a, horizon), (a + 1.2, 4.1), (a + 2.4, 3.3), (a + 3.9, 4.6), (a + 5.4, 3.4), (b, 3.9), (b, horizon)], closed=True, color=GREY, width=0.5, fill=tint(ground if k == 0 else GREY, 0.35), layer=BACK)
        c.path([(a + 0.5, 2.7), (a + 1.6, 4.4), (a + 2.7, 2.7)], closed=True, width=1.0, fill=cloth)
        c.path([(a + 1.35, 2.7), (a + 1.6, 4.4), (a + 1.85, 2.7)], closed=True, width=0.8, fill="#4B4038")
        if k == 0:
            c.circle((a + 5.6, 5.0), 0.42, color=None, fill="#F08A24", layer=BACK)
        else:
            for _ in range(26):
                c.circle((luck.uniform(a + 0.1, b - 0.1), luck.uniform(3.2, 7.5)), 0.045, color=None, fill="white", layer=BACK)
        x = a + 4.3
        top = cartridge(c, x, 1.25, 1.0, 0.5)
        c.segment((x, top), (x, top + 0.35), width=2.4)
        c.segment((x - 0.75, top + 0.35), (x + 0.75, top + 0.35), width=1.6)
        for s in (-0.75, 0.75):
            c.segment((x + s, top + 0.35), (x + s, top + 1.3), width=1.2)
        for s in (-0.42, 0, 0.42):
            tongue(c, x + s * (0.75 if k else 1), top + 0.4, size, fire)
        c.rounded_rect(x - 0.95, top + 1.3, x + 0.95, top + 2.45, 0.15, width=1.2, fill="#9AA3AD")
        c.segment((x + 0.95, top + 2.15), (x + 1.75, top + 2.25), width=2.2)
        c.rounded_rect(x - 1.02, top + 2.45, x + 1.02, top + 2.58, 0.05, width=1.0, fill="#7D868F")
        words(c, a + 3.2, 0.45, name)
