"""F1, Chapter 4, fig:slo-chapter-map. Four ways to a slope, each with a small picture and what to watch."""

import math
import random

from _f1_04 import AIR, OTHER, SLOPE, THIRD

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

K = 0.55


def fall(x):
    return 3.8 * math.exp(-K * x)


_rng = random.Random(4)                                # simulated readings, with a fixed seed
READ = [(0.4 + 0.4 * i, fall(0.4 + 0.4 * i) + _rng.gauss(0, 0.16)) for i in range(9)]
_x = [p[0] for p in READ[1:6]]
_y = [p[1] for p in READ[1:6]]
_m = sum(_x) / 5
FIT = sum((x - _m) * y for x, y in zip(_x, _y, strict=True)) / sum((x - _m) ** 2 for x in _x)
MEAN = sum(_y) / 5

WORDS = (("two readings", ("mean slope", "Which interval?", "Which unit?")),
         ("one point", ("tangent", "Is there a corner?", "Height or slope?")),
         ("a formula", ("rules", "Is the unknown", "below or upstairs?")),
         ("a table", ("best line", "Too close: noise.", "Too far: the bend.")))


@figure("f1-04-chapter-map", size=(FULL, 2.5), kind="drawing",
        alt="Four small pictures of the same falling curve. Two readings give the mean slope: which interval, which unit? One point "
            "gives the tangent: is there a corner, height or slope? A formula gives the slope by rules: is the unknown "
            "below or upstairs? A table gives the slope of the best line: too close is noise, too far is the bend.")
def chapter_map(c):
    for i, (head, (way, first, second)) in enumerate(WORDS):
        x0 = 5.4 * i
        f = ph.Frame(c, (0, 4), (0, 4.2), box=(x0, 2.9, x0 + 4.5, 6.7))
        f.axes("", "", "", "", xticks=(), yticks=(), over=0.2)
        c.text((x0, 7.6), head, pos="right", gap=0)
        if i < 3:
            c.curve(f.fn(fall, 0.05, 3.9), color=AIR, width=1.6)
        if i == 0:
            a, b = f(0.6, fall(0.6)), f(3.0, fall(3.0))
            c.segment(a, b, color=SLOPE, width=1.3)
            c.points([a, b], color=SLOPE, r=2.6)
        elif i == 1:
            y, s = fall(1.4), -K * fall(1.4)
            c.segment(f(0.2, y - 1.2 * s), f(3.0, y + 1.6 * s), color=OTHER, width=1.3)
            c.points([f(1.4, y)], color=OTHER, r=2.6)
        elif i == 2:
            c.label(f(1.3, 3.5), r"c_0\,\mathrm{e}^{-kt}", pos="right", color=AIR)
            c.label(f(1.3, 2.5), r"-k\,c_0\,\mathrm{e}^{-kt}", pos="right", color=THIRD)
        else:
            c.points([f(*p) for p in READ], color=AIR, r=2.2)
            c.segment(f(0.3, MEAN + FIT * (0.3 - _m)), f(2.9, MEAN + FIT * (2.9 - _m)), color=SLOPE, width=1.3)
        c.text((x0, 2.1), way, pos="right", gap=0, color=(SLOPE, OTHER, THIRD, SLOPE)[i])
        c.text((x0, 1.1), first, pos="right", gap=0)
        c.text((x0, 0.2), second, pos="right", gap=0)
