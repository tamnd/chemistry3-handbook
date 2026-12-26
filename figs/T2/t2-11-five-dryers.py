"""T2, Chapter 11, fig:scd-five-dryers. Five dryers as models: trays, a turning drum, a belt, a spray and a floating bed. The red arrows are
warm air."""

import math
import random

from _t2 import BACK, GREY, MOLECULES, WATER, flux, page, tint, words
from _t2_01 import rect
from _t2_11 import SAND
from chb.figlib import FULL, figure


@figure("t2-11-five-dryers", size=(FULL, 2.8), kind="apparatus",
        alt="Five small machines in a row. Air passes over wet solid on trays, through grains that fall in a drum, through a belt "
            "with leaves, around small drops in a tower, and from below through grains that float.")
def views(c):
    page(c, FULL, 2.8)
    xs = [1.35 + 2.68 * i for i in range(5)]
    y0, y1 = 1.7, 5.7
    for x, name, say in zip(xs, ("trays", "drum", "belt", "spray", "floating bed"), (["slow and", "gentle"], ["lifts and", "drops grains"], ["for leaves", "and slices"], ["seconds", "for each drop"], ["air all round", "each grain"]), strict=True):
        words(c, x, 6.55, name)
        words(c, x, 0.8, say, colour="mutedtext")
    x = xs[0]
    rect(c, x - 1.05, y0, x + 1.05, y1, colour="ink", width=1.2)
    for j in range(4):
        y = 2.15 + 0.92 * j
        c.segment((x - 0.75, y), (x + 0.75, y), color="ink", width=1.3)
        rect(c, x - 0.7, y + 0.03, x + 0.7, y + 0.22, colour=None, fill=SAND, k=0.3, width=0)
        flux(c, (x - 0.85, y + 0.5), (x + 0.9, y + 0.5), "heat")
    x = xs[1]
    m = (x, 3.7)
    c.circle(m, 1.12, color="ink", width=1.4)
    low = [(m[0] + 1.06 * math.cos(math.radians(a)), m[1] + 1.06 * math.sin(math.radians(a))) for a in range(215, 356, 7)]
    c.path(low, closed=True, color=None, fill=tint(SAND, 0.4), layer=BACK)
    rng = random.Random(4)
    for a in (0, 60, 120, 180):
        p = math.radians(a)
        c.segment((m[0] + 1.12 * math.cos(p), m[1] + 1.12 * math.sin(p)), (m[0] + 0.86 * math.cos(p), m[1] + 0.86 * math.sin(p)), color="ink", width=1.3)
    for _ in range(16):
        c.circle((x + rng.uniform(-0.55, 0.7), 3.35 + rng.uniform(0, 1.1)), 0.06, n=24, fill=SAND, color=SAND, width=0.3)
    c.arc(m, 1.35, 60, 125, color="ink", width=1.2, arrow="->")
    c.circle((x - 0.35, 3.0), 0.0001, color=None)
    flux(c, (x - 0.75, 2.25), (x + 0.75, 2.25), "heat")
    x = xs[2]
    for s in (-0.85, 0.85):
        c.circle((x + s, 3.5), 0.22, color="ink", width=1.2, fill=tint(GREY, 0.8))
    c.segment((x - 0.85, 3.72), (x + 0.85, 3.72), color="ink", width=1.4)
    c.segment((x - 0.85, 3.28), (x + 0.85, 3.28), color="ink", width=1.4)
    for i in range(5):
        rect(c, x - 0.8 + 0.33 * i, 3.78, x - 0.56 + 0.33 * i, 3.98, colour=MOLECULES, fill=MOLECULES, k=0.5, width=0.6)
    c.arrow((x - 0.6, 4.4), (x + 0.6, 4.4), color="ink", width=1.0)
    for s in (-0.5, 0.0, 0.5):
        flux(c, (x + s, 2.0), (x + s, 3.15), "heat")
        flux(c, (x + s, 4.65), (x + s, 5.6), "heat")
    x = xs[3]
    c.path([(x - 0.95, y1), (x - 0.95, 2.9), (x - 0.2, y0), (x + 0.2, y0), (x + 0.95, 2.9), (x + 0.95, y1)], closed=True, color="ink", width=1.3)
    for i in range(6):
        for j in range(5):
            a = (i - 2.5) * 0.16 * (1 + 0.42 * j)
            if abs(a) < 0.72:
                c.circle((x + a, 5.25 - 0.42 * j), 0.055 - 0.005 * j, n=20, fill=WATER if j < 2 else SAND, color=WATER if j < 2 else SAND, width=0.3)
    c.segment((x, y1 + 0.3), (x, 5.45), color="ink", width=2.0)
    for s in (-1, 1):
        flux(c, (x + 0.78 * s, 5.5), (x + 0.78 * s, 3.4), "heat")
    x = xs[4]
    rect(c, x - 0.95, y0, x + 0.95, y1, colour="ink", width=1.3)
    c.segment((x - 0.95, 2.75), (x + 0.95, 2.75), color="ink", width=1.6, dash="dotted")
    for _ in range(34):
        c.circle((x + rng.uniform(-0.82, 0.82), rng.uniform(2.95, 4.5)), 0.085, n=24, fill=tint(SAND, 0.4), color=SAND, width=0.5)
    for s in (-0.55, 0, 0.55):
        flux(c, (x + s, 1.8), (x + s, 2.65), "heat")
        flux(c, (x + s, 4.7), (x + s, 5.6), "heat")
