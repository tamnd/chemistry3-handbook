"""F2, Chapter 10, fig:mel-apparatus. A block of metal with a heater, a thermometer and a tube, cut open, with its lamp and its lens."""

import math
import random

from _f2_04 import STEEL
from _f2_04_glass import eye
from _f2_10 import HOT, crystal, tint, words

from chb.figlib import FULL, figure

LIGHT = "#E9C46A"


@figure("f2-10-apparatus-in-section", size=(FULL, 2.7), kind="apparatus",
        alt="A block of metal, cut open. A thermometer stands in a wide hole and a thin tube in a narrow one, so that the powder and the bulb are at the same height. A heater "
            "lies under them in the block. Light from a lamp on the left goes through a hole in the block and past the powder to a lens and an eye on the right.")
def apparatus(c):
    c.view(-9.4, 9.4, -4.2, 5.2)
    c.rounded_rect(-3, -3.4, 3, 2.4, 0.2, fill=tint(STEEL, 0.62), width=1.0)
    c.polygon([(-3, -0.55), (3, -0.55), (3, 0.55), (-3, 0.55)], fill="white", color=None)
    c.polygon([(-6.6, -0.3), (5.0, -0.42), (5.0, 0.42), (-6.6, 0.3)], fill=tint(LIGHT, 0.55), color=None)
    for y in (-0.55, 0.55):
        c.segment((-3, y), (3, y), width=0.8)
    c.polygon([(-1.75, -0.9), (-0.55, -0.9), (-0.55, 2.4), (-1.75, 2.4)], fill="white", width=0.8)
    c.path([(-1.5, 0), (-0.8, 0), (-0.8, 4.8), (-1.5, 4.8)], closed=True, fill="white", width=0.8)
    c.segment((-1.15, 0), (-1.15, 3.5), color=HOT, width=1.8)
    c.circle((-1.15, -0.1), 0.42, fill=HOT, width=0.8)
    c.polygon([(0.75, -0.8), (1.45, -0.8), (1.45, 2.4), (0.75, 2.4)], fill="white", width=0.8)
    c.path([(0.9, 3.7), (0.9, -0.55), (1.3, -0.55), (1.3, 3.7)], width=0.9, fill="white")
    rnd = random.Random(2)
    for i in range(9):
        crystal(c, 1.1 + (0.07 if i % 2 else -0.07), -0.42 + 0.1 * i, 0.085, rnd)
    for i in range(6):
        c.circle((-2.0 + 0.8 * i, -2.3), 0.24, fill=tint(HOT, 0.35), color=HOT, width=0.9)
    c.circle((-7.2, 0), 0.75, fill=tint(LIGHT, 0.2), width=0.9)
    bow = [(0.42 * math.cos(t), 1.25 * math.sin(t)) for t in [math.pi * k / 24 - math.pi / 2 for k in range(25)]]
    c.path([(5.0 + u, v) for u, v in bow] + [(5.0 - u, -v) for u, v in bow], closed=True, fill="white", width=1.0)
    eye(c, (7.6, 0), 180, 0.8)
    c.text((-7.2, -1.4), "lamp", gap=0, size="small")
    c.text((5.0, -1.8), "lens", gap=0, size="small")
    c.text((0, -2.95), "heater in the block", gap=0, size="small")
    words(c, -1.9, 4.3, ["thermometer"], 0.6, pos="left")
    words(c, 1.7, 3.2, ["tube with the powder"], 0.6)
