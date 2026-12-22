"""P2, Chapter 12, fig:cor-lab-setup. Six upturned glasses with steel wool in a dish of water, all on one scale in cm."""

import math
import random

from _p2_12 import COPPER, IRON, WATER, ZINC

from chb.figlib import BACK, FILL, FULL, figure, tint
from chb.figlib import physics as ph

COLOURS = "real"
R, H, DEEP = 2.8, 12.0, 2.0                                                  # cm: a glass of 0.3 L and the water in the dish
LONG, WIDE_ = 32.0, 22.0                                                     # cm: the dish
OIL = "#C9A227"
assert 290 < math.pi * R * R * H < 300
CLIMB = 1.2                                                                  # cm, a height on the way to 2.5
ALT = ("Left: a dish of 32 by 22 centimetres from above, with six upturned glasses in two rows. A is empty, B and C hold "
       "bare steel wool, D holds wool with a zinc strip round it, E wool with a copper strip round it, and F wool with "
       "oil. Right: one glass from the side. It stands upside down on two toothpicks in 2 centimetres of water. The "
       "wool sits at the closed end, on top. The water inside has climbed by the height h above the rim, and the glass "
       "is 12 centimetres high inside. A ruler stands beside it.")


def wool(c, x, y, rx, ry, seed, colour=IRON):
    rnd = random.Random(seed)
    for _ in range(26):
        a, b = rnd.uniform(0, 2 * math.pi), rnd.uniform(1.6, 4.2)
        q, s = rnd.uniform(0.75, 1.0), rnd.uniform(0.75, 1.0)
        p = [(x + q * rx * math.cos(a), y + q * ry * math.sin(a)),
             (x + rnd.uniform(-0.5, 0.5) * rx, y + rnd.uniform(-0.5, 0.5) * ry),
             (x + s * rx * math.cos(a + b), y + s * ry * math.sin(a + b))]
        c.path(p, smooth=True, width=0.6, color=colour)


@figure("p2-12-lab-setup", size=(FULL, 2.9), kind="apparatus", alt=ALT)
def lab_setup(c):
    # from above
    y0 = 1.0
    c.rounded_rect(0, y0, LONG, y0 + WIDE_, 1.6, width=1.3, fill=tint(WATER, 0.72))
    names = (("A", "empty"), ("B", "bare"), ("C", "bare"), ("D", "zinc"), ("E", "copper"), ("F", "oil"))
    for i, (letter, word) in enumerate(names):
        x, y = 5.6 + 10.4 * (i % 3), y0 + (16.4 if i < 3 else 6.4)
        c.circle((x, y), R + 0.3, width=1.1, fill="white")
        if letter == "F":
            c.circle((x, y), 2.35, color=None, fill=tint(OIL, 0.55))
        if letter != "A":
            wool(c, x, y, 2.2, 2.2, 10 + i)
        if letter in "DE":
            strip = ZINC if letter == "D" else COPPER
            c.arc((x, y), 2.35, 20, 330, width=2.6, color=strip)
        c.text((x, y - 4.5), f"{letter}: {word}", pos="center")
    c.text((LONG / 2, y0 + WIDE_ + 1.4), "the dish from above, 32 cm long", pos="center")
    # from the side
    x, floor = 46.0, 3.2
    rim = floor + 0.2
    c.path([(37.5, floor), (54.5, floor), (54.5, floor + DEEP), (37.5, floor + DEEP)], closed=True, color=None,
           fill=tint(WATER, 0.72), layer=BACK)
    c.path([(x - R, rim), (x + R, rim), (x + R, rim + H), (x - R, rim + H)], closed=True, color=None, fill="white", layer=BACK)
    c.path([(x - R, rim), (x + R, rim), (x + R, rim + CLIMB), (x - R, rim + CLIMB)], closed=True, color=None,
           fill=tint(WATER, 0.72), layer=FILL)
    c.path([(37.5, floor + 3.6), (37.5, floor), (54.5, floor), (54.5, floor + 3.6)], width=1.3)
    c.segment((37.5, floor + DEEP), (x - R, floor + DEEP), width=0.8, color=WATER)
    c.segment((x + R, floor + DEEP), (54.5, floor + DEEP), width=0.8, color=WATER)
    c.segment((x - R, rim + CLIMB), (x + R, rim + CLIMB), width=1.0, color=WATER)
    c.path([(x - R, rim), (x - R, rim + H), (x + R, rim + H), (x + R, rim)], width=1.3)
    for s in (-1, 1):
        c.circle((x + s * R, floor + 0.1), 0.13, width=0.6, fill="#D9B27C")
    wool(c, x, rim + H - 2.3, 2.5, 2.0, 4)
    # the ruler, and the two heights
    c.path([(39.6, rim), (41.2, rim), (41.2, rim + 13), (39.6, rim + 13)], closed=True, width=0.7, fill="#F3E6C4")
    for k in range(14):
        c.segment((41.2, rim + k), (40.4 if k % 5 else 40.0, rim + k), width=0.5)
    ph.dimension(c, (x + R + 1.2, rim), (x + R + 1.2, rim + CLIMB))
    c.text((x + R + 1.8, rim + CLIMB + 1.5), "$h$", pos="center")
    ph.dimension(c, (x + R + 4.6, rim), (x + R + 4.6, rim + H), "$12\\;\\mathrm{cm}$")
    c.text((x, rim + H + 2.6), "one glass from the side", pos="center")
    c.text((x, 1.4), "two toothpicks under the rim", pos="center")
